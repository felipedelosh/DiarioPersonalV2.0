"""
FelipedelosH
2025

Centralized Dependency Injector.

This is the only place thats concrete intance of implementations to use in all project.
All Code stay in dictionary:
* build_dependencies() >> Repositories, Servives & Use Cases.
* build_utils() >> Stateless helpers.

The order of instantiation mirrors the dependency graph: (Application) = (Infraestructure)
"""
# CORE\DependencyInjector.py

#Repositories
from Infraestructure.Repositories.FileDiaryRepository import FileDiaryRepository
from Infraestructure.Repositories.FileUsageRepository import FileUsageRepository
from Infraestructure.Repositories.FeelingRepository import FeelingRepository
from Infraestructure.Repositories.DreamRepository import FileDreamRepository
from Infraestructure.Repositories.DrugRepository import DrugRepository
from Infraestructure.Repositories.EconomyRepository import FileEconomyRepository
from Infraestructure.Repositories.FileDebitRepository import FileDebitRepository
from Infraestructure.Repositories.ScheduleRepository import ScheduleRepository
from Infraestructure.Repositories.BackupRepository import BackupRepository
#Services
from Infraestructure.Services.DiaryService import DiaryService
from Infraestructure.Services.UsageService import UsageService
from Infraestructure.Services.FeelingService import FeelingService
from Infraestructure.Services.DreamService import DreamService
from Infraestructure.Services.DrugService import DrugService
from Infraestructure.Services.EconomyService import EconomyService
from Infraestructure.Services.DebitService import DebitService
from Infraestructure.Services.FolderService import FolderService
from Infraestructure.Services.ScheduleService import ScheduleService
from Infraestructure.Services.BackupService import BackupService
#Use Cases
from Infraestructure.UseCases.GetAllPersonalDiaryInformation import GetAllPersonalDiaryInformation
from Infraestructure.UseCases.SaveDiaryPage import SaveDiaryPage
from Infraestructure.UseCases.loadDiaryPage import LoadDiaryPage
from Infraestructure.UseCases.SaveFeeling import SaveFeeling
from Infraestructure.UseCases.SaveDreamPage import SaveDreamPage
from Infraestructure.UseCases.LoadDreamPage import LoadDreamPage
from Infraestructure.UseCases.SaveDrugUsage import SaveDrugUsage
from Infraestructure.UseCases.SaveEconomyTAccountReport import SaveEconomyTAccountReport
from Infraestructure.UseCases.SaveDebitReport import SaveDebitReport
from Infraestructure.UseCases.loadAllDebitsPeerYear import LoadAllDebitsPeerYear
from Infraestructure.UseCases.PayDebit import PayDebit
from Infraestructure.UseCases.MakeDebtPayment import MakeDebtPayment
from Infraestructure.UseCases.GetAllFoldersInPath import GetAllFoldersInPath
from Infraestructure.UseCases.GetAllFilesInPath import GetAllFilesInPath
from Infraestructure.UseCases.LoadAllDebitsYearsRegistered import LoadAllDebitsYearsRegistered
from Infraestructure.UseCases.GetEconoyTAccountReport import GetEconoyTAccountReport
from Infraestructure.UseCases.GetAllInformationEconomy import GetAllInformationEconomy
from Infraestructure.UseCases.SaveSchedule24HReport import SaveSchedule24HReport
from Infraestructure.UseCases.SaveUsage import SaveUsage
from Infraestructure.UseCases.ChatWithFemputadora import ChatWithFemputadora
from Infraestructure.UseCases.GetAllYearsOfEconomyDebits import GetAllYearsOfEconomyDebits
from Infraestructure.UseCases.GetAllTAccountInformation import GetAllTAccountInformation
from Infraestructure.UseCases.GetAllTAccountInformationSegmentedByYear import GetAllTAccountInformationSegmentedByYear
from Infraestructure.UseCases.GetAllDiaryInformationWithTempFile import GetAllDiaryInformationWithTempFile
from Infraestructure.UseCases.GetPaginatedFromData import GetPaginatedFromData
from Infraestructure.UseCases.SaveScheduleDay24 import SaveScheduleDay24
from Infraestructure.UseCases.GetSchedulePredictionByDay import GetSchedulePredictionByDay
from Infraestructure.UseCases.FilterAllEconomyDataByDateAB import FilterAllEconomyDataByDateAB
from Infraestructure.UseCases.GetAllYearsOfDiaryUsage import GetAllYearsOfDiaryUsage
from Infraestructure.UseCases.GetAllYearsOfDrugsUsage import GetAllYearsOfDrugsUsage
from Infraestructure.UseCases.GetAllDrugsInformationFilterByYear import GetAllDrugsInformationFilterByYear
from Infraestructure.UseCases.GetAllFeelsInformationFilterByYear import GetAllFeelsInformationFilterByYear
from Infraestructure.UseCases.GetAllYearsOfFeelsUsage import GetAllYearsOfFeelsUsage
from Infraestructure.UseCases.GetAllYearsOfEconomyDebitsActives import GetAllYearsOfEconomyDebitsActive
# Femputadora
from CORE.FEMPUTADORA.Femputadora import Femputadora
# Graphics
from Infraestructure.Services.GraphEconomyRenderer import GraphEconomyRenderer
from Infraestructure.Services.GraphDrugsRenderer import GraphDrugsRenderer
from Infraestructure.Services.GraphFeelsRenderer import GraphFeelsRenderer
# Utils
from Infraestructure.config.ConfigManager import ConfigManager
from Infraestructure.config.LanguageManager import LanguageManager
from CORE.UTILS.TimeUtils import TimeUtils
from CORE.UTILS.EnigmaByLoko import Enigma
from CORE.UTILS.StringProcesor import StringProcesor


class DependencyInjector:
    @staticmethod
    def build_dependencies():
        # Config
        configManager = ConfigManager()
        languageManager = LanguageManager("ASSETS/LAN", "ES")

        # REPOSITORIES
        diary_repo = FileDiaryRepository()
        usage_repo = FileUsageRepository()
        feeling_repo = FeelingRepository()
        dream_repo = FileDreamRepository()
        drug_repo = DrugRepository()
        economy_repo = FileEconomyRepository()
        debit_repo = FileDebitRepository()
        schedule_repo = ScheduleRepository()
        backup_repo = BackupRepository()
        # END REPOSITORIES

        # SERVICES
        diary_service = DiaryService(diary_repo)
        usage_servide = UsageService(usage_repo)
        feeling_service = FeelingService(feeling_repo)
        dream_service = DreamService(dream_repo)
        drug_service = DrugService(drug_repo)
        economy_service = EconomyService(economy_repo)
        debit_service = DebitService(debit_repo)
        folder_service = FolderService()
        schedule_service = ScheduleService(schedule_repo)
        backup_service = BackupService(backup_repo)
        # END SERVICES

        # USECASES
        diary_use_case_get_all_info = GetAllPersonalDiaryInformation(folder_service, diary_service)
        folders_use_case_get_all = GetAllFoldersInPath(folder_service)
        files_use_case_get_all = GetAllFilesInPath(folder_service)
        diary_use_case_save_page = SaveDiaryPage(diary_service)
        diary_use_case_load_page = LoadDiaryPage(diary_service)
        diary_use_case_get_all_years_of_usages = GetAllYearsOfDiaryUsage(folder_service)
        feeling_use_case_save = SaveFeeling(feeling_service)
        dream_use_case_save_dream = SaveDreamPage(dream_service)
        dream_use_case_load_dream = LoadDreamPage(dream_service)
        drug_use_case_save_usage = SaveDrugUsage(drug_service)
        economy_use_case_get_taccount = GetEconoyTAccountReport(economy_service)
        economy_use_case_save_taccount = SaveEconomyTAccountReport(economy_service, economy_use_case_get_taccount)
        economy_use_case_get_all_info = GetAllInformationEconomy(folder_service, debit_service)
        economy_use_case_get_all_taccounts = GetAllTAccountInformation(folder_service, economy_service)
        economy_use_case_get_all_taccounts_segmented_by_year = GetAllTAccountInformationSegmentedByYear(folder_service, economy_service)
        debit_use_case_save_report = SaveDebitReport(debit_service)
        debit_use_case_load_all_debits_peer_year = LoadAllDebitsPeerYear(debit_service)
        debit_use_case_pay_debit = PayDebit(debit_service)
        debit_use_case_make_debit_payment = MakeDebtPayment(debit_service)
        debit_use_case_get_all_debits_registered = LoadAllDebitsYearsRegistered(folders_use_case_get_all, debit_use_case_load_all_debits_peer_year)
        debit_use_case_get_all_years_of_debits = GetAllYearsOfEconomyDebits(folder_service)
        debit_use_case_get_all_years_of_debits_active = GetAllYearsOfEconomyDebitsActive(folder_service, debit_service)
        schedule_use_case_save_24h_report = SaveSchedule24HReport(schedule_service)
        schedule_use_case_save_day_24 = SaveScheduleDay24(schedule_service)
        schedule_use_case_get_prediction_by_day = GetSchedulePredictionByDay(folders_use_case_get_all, files_use_case_get_all, schedule_service)
        diary_use_case_get_all_registred_information_with_temp_file = GetAllDiaryInformationWithTempFile(diary_use_case_get_all_info, economy_use_case_get_all_info, backup_service)
        filter_economy_data_by_dateAB = FilterAllEconomyDataByDateAB()
        drugs_use_case_get_all_years = GetAllYearsOfDrugsUsage(folder_service)
        drugs_use_case_get_all_information_filter_by_year = GetAllDrugsInformationFilterByYear(folder_service, drug_service)
        feels_use_case_get_all_information_filter_by_year = GetAllFeelsInformationFilterByYear(folder_service, feeling_service)
        feels_use_case_get_all_years = GetAllYearsOfFeelsUsage(folder_service)
        paginator_use_case = GetPaginatedFromData()
        usage_use_case_save = SaveUsage(usage_servide)
        # END USECASES

        femputadora = Femputadora()
        chat_femputadora_use_case = ChatWithFemputadora(femputadora)
        
        return {
            "folders_use_case_get_all": folders_use_case_get_all,
            "diary_use_case_save_page": diary_use_case_save_page,
            "diary_use_case_load_page": diary_use_case_load_page,
            "diary_use_case_get_all_years_of_usages": diary_use_case_get_all_years_of_usages,
            "dream_use_case_save_dream": dream_use_case_save_dream,
            "dream_use_case_load_dream": dream_use_case_load_dream,
            "feeling_use_case_save": feeling_use_case_save,
            "drug_use_case_save_usage": drug_use_case_save_usage,
            "economy_use_case_save_taccount": economy_use_case_save_taccount,
            "economy_use_case_get_taccount": economy_use_case_get_taccount,
            "economy_use_case_get_all_info": economy_use_case_get_all_info,
            "economy_use_case_get_all_taccounts": economy_use_case_get_all_taccounts,
            "economy_use_case_get_all_taccounts_segmented_by_year": economy_use_case_get_all_taccounts_segmented_by_year,
            "debit_use_case_save_report": debit_use_case_save_report,
            "debit_use_case_load_all_debits_peer_year": debit_use_case_load_all_debits_peer_year,
            "debit_use_case_pay_debit": debit_use_case_pay_debit,
            "debit_use_case_make_debit_payment": debit_use_case_make_debit_payment,
            "debit_use_case_get_all_debits_registered": debit_use_case_get_all_debits_registered,
            "debit_use_case_get_all_years_of_debits": debit_use_case_get_all_years_of_debits,
            "debit_use_case_get_all_years_of_debits_active": debit_use_case_get_all_years_of_debits_active,
            "schedule_use_case_save_24h_report": schedule_use_case_save_24h_report,
            "schedule_use_case_save_day_24": schedule_use_case_save_day_24,
            "schedule_use_case_get_prediction_by_day": schedule_use_case_get_prediction_by_day,
            "diary_use_case_get_all_registred_information_with_temp_file": diary_use_case_get_all_registred_information_with_temp_file,
            "filter_economy_data_by_dateAB": filter_economy_data_by_dateAB,
            "drugs_use_case_get_all_years": drugs_use_case_get_all_years,
            "drugs_use_case_get_all_information_filter_by_year": drugs_use_case_get_all_information_filter_by_year,
            "feels_use_case_get_all_information_filter_by_year": feels_use_case_get_all_information_filter_by_year,
            "feels_use_case_get_all_years": feels_use_case_get_all_years,
            "paginator_use_case": paginator_use_case,
            "usage_use_case_save": usage_use_case_save,
            "chat_femputadora_use_case": chat_femputadora_use_case,
            "config": configManager,
            "lang": languageManager
            #...
        }


    @staticmethod
    def build_utils():
        time_util = TimeUtils()
        enigma = Enigma()
        string_procesor = StringProcesor()
        graphics_renderder = GraphEconomyRenderer()
        graphics_drugs_renderder = GraphDrugsRenderer()
        graphics_feels_renderder = GraphFeelsRenderer()

        return {
            "time_util": time_util,
            "enigma": enigma,
            "string_procesor": string_procesor,
            "graphics_renderder": graphics_renderder,
            "graphics_drugs_renderder": graphics_drugs_renderder,
            "graphics_feels_renderder": graphics_feels_renderder
        }
