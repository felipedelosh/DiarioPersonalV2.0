
"""
FelipedelosH
2026
"""
import os

from Application.UseCases.IGetAllYearsOfEconomyDebits import IGetAllYearsOfEconomyDebits
from Application.Services.IFolderService import IFolderService
from Application.Services.IDebitServive import IDebitService
from Domain.Entities.Response import Response


class GetAllYearsOfEconomyDebitsActive(IGetAllYearsOfEconomyDebits):

    def __init__(self, service_folder: IFolderService, service_debit: IDebitService):
        self.service_folder = service_folder
        self.service_debit = service_debit

    def execute(self, base_path) -> Response:
        _data = self.service_folder.get_all_folders_in_path(base_path)

        if not _data["success"] or _data["qty"] <= 0:
            return Response.response(False, [], 0)

        _YYYY = list(_data["data"].values())
        _YYYY_with_active_debits = []

        for itterYYYY in _YYYY:
            if self._year_has_unpaid_debits(base_path, itterYYYY):
                _YYYY_with_active_debits.append(itterYYYY)

        return Response.response(True, _YYYY_with_active_debits, len(_YYYY_with_active_debits))

    def _year_has_unpaid_debits(self, base_path, year) -> bool:
        """
        Retorna True si existe al menos una deuda
        pendiente en el año consultado.
        """

        _debitPath = os.path.join(base_path, str(year))

        _data_files = self.service_folder.get_all_files_in_path_by_ext(
            _debitPath, ".csv"
        )

        if not _data_files["success"] or _data_files["qty"] <= 0:
            return False

        for itterFile in _data_files["data"]:

            _file_path_debit = os.path.join(_debitPath, itterFile)

            _request_debit = self.service_debit.get_debit_by_path(
                _file_path_debit
            )

            if not _request_debit["success"] or _request_debit["qty"] <= 0:
                continue

            _debit_data = _request_debit["data"]
            _debit_text = next(iter(_debit_data.values()), "")

            _lines = str(_debit_text).strip().splitlines()

            if not _lines:
                continue

            # Only read the main debit information.
            _main_data = _lines[0].rsplit("|", 1)

            if len(_main_data) != 2:
                continue

            _pay_key = _main_data[1].strip().casefold()

            if _pay_key == "pendiente":
                return True

        return False
