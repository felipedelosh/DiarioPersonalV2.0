"""
FelipedelosH
2025
"""
import tkinter as tk
from tkinter import ttk as ttk
from Infraestructure.GUI.Screen import Screen
from Infraestructure.GUI.views.PopupView import PopupView
from Infraestructure.GUI.views.PopupConfirmView import PopupConfirmView
from Infraestructure.GUI.views.PopupInputView import PopupInputView
from Infraestructure.GUI.views.PopupDateInputView import PopupDateInputView

class FinancesView(Screen):
    def render(self, x, y):
        self.canvas["bg"]="yellow"
        self.canvas.place(x=x, y=y)
        self._w = float(self.canvas["width"])
        self._h =float(self.canvas["height"])
        self.btns = []
        self.btnMainMenu = None
        self._tempCurrentElementsOptions = [] # TO DELETE AFTER USE OR CHANGE VIEW
        self._tempDebitArrayItems = []
        self.lang = self.manager.controller.dependencies["lang"]
        self.stringProcesor = self.manager.controller.utils["string_procesor"]
        lblTitle = tk.Label(self.canvas, text=self.lang.getText("economy_title"))
        self.current_page_debit_history = 0
        lblTitle.place(x=self._w*0.38, y=self._h*0.05)
        _options = self.lang.getText("economy_options")
        self.renderButons(_options, self._w, self._h)

    def renderButons(self, _options, _w, _h):
        _total_butons = len(_options)
        if _total_butons > 0:
            _total_btns_w = 0
            for i in _options:
                btn = tk.Button(self.canvas, text=i, command=lambda opt=i: self.drawBtnInterface(_options, opt))
                _total_btns_w = _total_btns_w + btn.winfo_reqwidth()
                self.btns.append(btn)

            _space_free = _w - _total_btns_w
            _spacing = _space_free / (_total_butons + 1)
            current_x = _spacing
            for btn in self.btns:
                btn.place(x=current_x, y=_h * 0.18)
                current_x += btn.winfo_reqwidth() + _spacing

    def drawBtnInterface(self, _options, opt):
        if opt == _options[0]:
            self.deleteOption()
            self.drawTAccountOption()
        if opt == _options[1]:
            self.deleteOption()
            print("Trabajo")
        if opt == _options[2]:
            self.deleteOption()
            print("Ahorros")
        if opt == _options[3]:
            self.deleteOption()
            self.drawDebitsOption()
        if opt == _options[4]:
            self.deleteOption()
            self.drawSummaryOption()
            self.drawBtnBackToMainMenu()
        if opt == _options[5]:
            self.deleteOption()
            self.drawSearchOption()

    def deleteOption(self):
        self.deleteDisplayedDrawOption()
        for widget in self._tempCurrentElementsOptions:
            widget.destroy()
        self._tempCurrentElementsOptions.clear()

    # T ACCOUNTS
    def drawTAccountOption(self):
        _itemsDiplayed = 10
        _concepts = []
        _debits = []
        _credits = []
        _hplus = 0.27
        _h = self._h - (self._h * _hplus)
        _dh = (_h / _itemsDiplayed) * 0.75
        lblConcept = tk.Label(self.canvas, text=self.lang.getText("economy_concept"))
        self._tempCurrentElementsOptions.append(lblConcept)
        lblConcept.place(x=self._w * 0.22, y=self._h * 0.27)
        lblDebit = tk.Label(self.canvas, text=self.lang.getText("economy_debit"))
        self._tempCurrentElementsOptions.append(lblDebit)
        lblDebit.place(x=self._w * 0.56, y=self._h * 0.27)
        lblCredit = tk.Label(self.canvas, text=self.lang.getText("economy_credit"))
        self._tempCurrentElementsOptions.append(lblCredit)
        lblCredit.place(x=self._w * 0.8, y=self._h * 0.27)
        lblday = tk.Label(self.canvas, text=self.lang.getText("economy_day"))
        self._tempCurrentElementsOptions.append(lblday)
        lblday.place(x=self._w * 0.1, y=self._h * 0.9)
        _currentDD = self.manager.controller.utils["time_util"].getCurrentDD()
        _currentMM = self.manager.controller.utils["time_util"].getCurrentMM()
        cmbxNrDays = ttk.Combobox(self.canvas, state='readonly', width=4)
        self._tempCurrentElementsOptions.append(cmbxNrDays)
        cmbxNrDays['values'] = [x for x in range(1, self.manager.controller.utils["time_util"].getNumberOfDaysInXMM(_currentMM - 1) + 1)]
        cmbxNrDays.current(_currentDD-1)
        cmbxNrDays.place(x=self._w * 0.15, y=self._h * 0.9)
        lblMonth = tk.Label(self.canvas, text=self.lang.getText("economy_month"))
        self._tempCurrentElementsOptions.append(lblMonth)
        lblMonth.place(x=self._w * 0.25, y=self._h * 0.9)
        cmbxNrMonth = ttk.Combobox(self.canvas, state='readonly', width=4)
        self._tempCurrentElementsOptions.append(cmbxNrMonth)
        cmbxNrMonth['values'] = [x for x in range(1, _currentMM + 1)]
        cmbxNrMonth.current(_currentMM - 1)
        cmbxNrMonth.place(x=self._w * 0.3, y=self._h * 0.9)

        btnSaveTAccount = tk.Button(self.canvas, text=self.lang.getText("text_button_save"), command=lambda: self.saveTAccounts(_itemsDiplayed, cmbxNrMonth, cmbxNrDays, _concepts, _debits, _credits))
        self._tempCurrentElementsOptions.append(btnSaveTAccount)
        btnSaveTAccount.place(x=self._w * 0.66, y=self._h * 0.89)

        btnLoadTAccount = tk.Button(self.canvas, text=self.lang.getText("text_button_load"), command=lambda: self.getTAccountsByDate(cmbxNrDays, cmbxNrMonth,_itemsDiplayed, _concepts, _debits, _credits))
        self._tempCurrentElementsOptions.append(btnLoadTAccount)
        btnLoadTAccount.place(x=self._w * 0.76, y=self._h * 0.89)
        
        btnSerachTAccount = tk.Button(self.canvas, text=self.lang.getText("text_button_load"))
        self._tempCurrentElementsOptions.append(btnSerachTAccount)
        btnSerachTAccount.place(x=self._w * 0.86, y=self._h * 0.89)

        for i in range(_itemsDiplayed):
            lblIndex = tk.Label(self.canvas, text=str(i+1) + " :")
            self._tempCurrentElementsOptions.append(lblIndex)
            _y = ((self._h * _hplus) + (_dh * (i + 1)))
            lblIndex.place(x=self._w * 0.03, y=_y)
            txtConcept = tk.Entry(self.canvas, width=40)
            self._tempCurrentElementsOptions.append(txtConcept)
            _concepts.append(txtConcept)
            _concepts[i].place(x=self._w * 0.09, y=_y)
            txtDebit = tk.Entry(self.canvas, width=22)
            self._tempCurrentElementsOptions.append(txtDebit)
            _debits.append(txtDebit)
            _debits[i].place(x=self._w * 0.5, y=_y)
            txtCredit = tk.Entry(self.canvas, width=22)
            self._tempCurrentElementsOptions.append(txtCredit)
            _credits.append(txtCredit)
            _credits[i].place(x=self._w * 0.75, y=_y)

    def saveTAccounts(self, itemsDiplayed, cmbxNrMonth, cmbxNrDays, concepts, debits, credits):
        _errorCounter = 0
        _isSomeData = False
        _tAccountData = ""
        for i in range(itemsDiplayed):
            _itterConcep = concepts[i].get()
            _itterDebit = debits[i].get()
            _itterCredit = credits[i].get()

            if not self._isTAccountsReportValid(_itterConcep, _itterDebit, _itterCredit):
                _errorCounter = _errorCounter + 1
                concepts[i]["bg"] = "red"
                debits[i]["bg"] = "red"
                credits[i]["bg"] = "red"
            else:
                concepts[i]["bg"] = "white"
                debits[i]["bg"] = "white"
                credits[i]["bg"] = "white"

                if str(_itterConcep).strip() == "":
                    continue

                if str(_itterDebit).strip() == "":
                    _itterDebit = 0

                if str(_itterCredit).strip() == "":
                    _itterCredit = 0

                _isSomeData = True
                _tAccountData = _tAccountData + f"{_itterConcep};{_itterDebit};{_itterCredit}\n"           

        if _errorCounter > 0:
            PopupView(self.master, self.manager, self.lang.getText("error_economy_report_save"), "ERROR").render(500, 300)
            return
        
        if not _isSomeData:
            PopupView(self.master, self.manager, self.lang.getText("error_economy_report_save_no_info"), "ERROR").render(500, 300)
            return
        
        # SAVE TAccount
        if _isSomeData:
            _path = self.manager.controller.pathController.getPathByCODE("ECONOMY_TACCOUNTS_CURRENT_YYYY")
            _currentMonth = int(cmbxNrMonth.get())
            _currentDay = cmbxNrDays.get()
            _currentMonth = self.lang.getText("month_names")[_currentMonth - 1]
            _path = f"{_path}{_currentMonth} {_currentDay}.csv"
            data = _tAccountData[:-1] # Delete last break line.

            _status = self.manager.controller.dependencies["economy_use_case_save_taccount"].execute(_path, data)

            if _status:
                PopupView(self.master, self.manager, self.lang.getText("ok_economy_save_report"), "SAVE").render(500, 300)
                _path = self.manager.controller.pathController.getPathByCODE("USAGES")
                YYYY = self.manager.controller.utils["time_util"].getCurrentYYYY()
                typeUsage = "economy"
                timeStamp = f"{self.manager.controller.utils["time_util"].getTimeStamp()} {self.manager.controller.utils["time_util"].getCurrentHHMMSS()}"
                self.manager.controller.dependencies["usage_use_case_save"].execute(_path, YYYY, typeUsage, timeStamp)

                self._clearTACountsDataAfterSave(itemsDiplayed, concepts, debits, credits)
            else:
                PopupView(self.master, self.manager, self.lang.getText("error_diary_page_save"), "ERROR").render(500, 300)
                return
    
    def _clearTACountsDataAfterSave(self, itemsDiplayed, concepts, debits, credits):
        for i in range(itemsDiplayed):
            concepts[i].delete(0, tk.END)
            debits[i].delete(0, tk.END)
            credits[i].delete(0, tk.END)

    def _isTAccountsReportValid(self, concept, debit, credit):
        try:
            if str(concept).strip() == "" and str(debit).strip() == "" and str(credit).strip() == "":
                return True
            
            if str(concept).strip() != "" and str(debit).strip() == "" and str(credit).strip() == "":
                return False
            
            if str(debit).strip() != "" and str(credit).strip() != "":
                return False
        
            if str(concept).strip() == "" and (str(debit).strip() != "" or str(credit).strip() != ""):
                return False
            
            if str(debit).strip() != "":
                if int(debit) < 0:
                    return False
            
            if str(credit).strip() != "":
                if int(credit) < 0:
                    return False
            
            return True
        except:
            return False
        
    def getTAccountsByDate(self, cmbxNrDays, cmbxNrMonth, _itemsDiplayed, _concepts, _debits, _credits):
        _DD = cmbxNrDays.get()
        _MM = int(cmbxNrMonth.get())
        
        if _DD and _MM:
            _MM_NAME = self.lang.getText("month_names")[_MM - 1]
            path = self.manager.controller.pathController.getPathByCODE("ECONOMY_TACCOUNTS_CURRENT_YYYY")
            _find_target = f"{_MM_NAME} {_DD}.csv"
            _find_target = f"{path}{_find_target}"
            
            _data = self.manager.controller.dependencies["economy_use_case_get_taccount"].execute(_find_target)

            if _data["success"] and _data["data"]:
                key = next(iter(_data["data"]))
                value = _data["data"][key]

                for i in range(_itemsDiplayed):
                    _concepts[i].delete(0, tk.END)
                    _debits[i].delete(0, tk.END)
                    _credits[i].delete(0, tk.END)

                _counter = 0
                for itterTAccount in str(value).split("\n"):
                    try:
                        _ittTAcc = str(itterTAccount).split(";")

                        _ittTAccConcep = _ittTAcc[0]
                        _concepts[_counter].delete(0, tk.END)
                        _concepts[_counter].insert(0, _ittTAccConcep)
                        _ittTAccCredit = _ittTAcc[1]
                        _debits[_counter].delete(0, tk.END)
                        _debits[_counter].insert(0, _ittTAccCredit)
                        _ittTAccDebit = _ittTAcc[2]
                        _credits[_counter].delete(0, tk.END)
                        _credits[_counter].insert(0, _ittTAccDebit)

                        _counter = _counter + 1
                    except:
                        pass
            else:
                PopupView(self.master, self.manager, self.lang.getText("text_find_error"), "ERROR").render(500, 300)

        else:
            PopupView(self.master, self.manager, self.lang.getText("text_find_error"), "ERROR").render(500, 300)
    # T ACCOUNTS

    # DEBITS
    def drawDebitsOption(self):
        self._tempDebitArrayItems = []
        btnNewDebit = tk.Button(self.canvas, text=self.lang.getText("debit_btn_new_debit"), command=lambda: self.drawNewDebit())
        self._tempCurrentElementsOptions.append(btnNewDebit)
        btnNewDebit.place(x=self._w * 0.26, y=self._h * 0.3)

        btnDebitPayment = tk.Button(self.canvas, text=self.lang.getText("debit_btn_debit_payment"), command=lambda: self.drawDebitPayments())
        self._tempCurrentElementsOptions.append(btnDebitPayment)
        btnDebitPayment.place(x=self._w * 0.42, y=self._h * 0.3)

        btnHistoryDebit = tk.Button(self.canvas, text=self.lang.getText("debit_btn_debit_history"), command=lambda: self.drawDebitHistory())
        self._tempCurrentElementsOptions.append(btnHistoryDebit)
        btnHistoryDebit.place(x=self._w * 0.6, y=self._h * 0.3)


    def drawNewDebit(self):
        self.deleteDisplayedDrawOption()

        lblDebitTile = tk.Label(self.canvas, text=self.lang.getText("debit_main_title"))
        self._tempDebitArrayItems.append(lblDebitTile)
        lblDebitTile.place(x=self._w * 0.06, y=self._h * 0.42)
        lblAmounth = tk.Label(self.canvas, text=self.lang.getText("debit_amount"))
        self._tempDebitArrayItems.append(lblAmounth)
        lblAmounth.place(x=self._w * 0.06, y=self._h * 0.47)
        txtAmounth = tk.Entry(self.canvas, width=15)
        self._tempDebitArrayItems.append(txtAmounth)
        txtAmounth.place(x=self._w * 0.14, y=self._h * 0.473)
        lblDebitInterest = tk.Label(self.canvas, text=self.lang.getText("debit_interest"))
        self._tempDebitArrayItems.append(lblDebitInterest)
        lblDebitInterest.place(x=self._w * 0.33, y=self._h * 0.47)
        txtDebitInterest = tk.Entry(self.canvas, width=6)
        self._tempDebitArrayItems.append(txtDebitInterest)
        txtDebitInterest.place(x=self._w * 0.46, y=self._h * 0.473)
        lblDeadLine = tk.Label(self.canvas, text=self.lang.getText("debit_deathline"))
        self._tempDebitArrayItems.append(lblDeadLine)
        lblDeadLine.place(x=self._w * 0.58, y=self._h * 0.47)
        txtDeadLine  = tk.Entry(self.canvas, width=18, fg="gray")
        txtDeadLine.insert(0, self.lang.getText("text_format_date"))
        txtDeadLine.bind("<FocusIn>", lambda e, entry=txtDeadLine: self._clear_placeholder_economy_search_moviments_date(entry))
        txtDeadLine.bind("<FocusOut>", lambda e, entry=txtDeadLine: self._add_placeholder_economy_search_moviments_date(entry))
        self._tempDebitArrayItems.append(txtDeadLine)
        txtDeadLine.place(x=self._w * 0.77, y=self._h * 0.473) 
        lblDebitDescription = tk.Label(self.canvas, text=self.lang.getText("debit_description"))
        self._tempDebitArrayItems.append(lblDebitDescription)
        lblDebitDescription.place(x=self._w * 0.06, y=self._h * 0.54)
        txtDebitDescription = tk.Text(self.canvas, width=73, height=3, wrap="word")
        self._tempDebitArrayItems.append(txtDebitDescription)
        txtDebitDescription.place(x=self._w * 0.06, y=self._h * 0.59)

        btnSave = tk.Button(self.canvas, text=self.lang.getText("text_button_save"), command=lambda: self.saveDebit(txtAmounth, txtDebitInterest, txtDeadLine, txtDebitDescription))
        self._tempCurrentElementsOptions.append(btnSave)
        self._tempDebitArrayItems.append(btnSave)
        btnSave.place(x=self._w * 0.44, y=self._h * 0.69)

    def drawDebitPayments(self):
        self.deleteDisplayedDrawOption()

        lblSelectYYY = tk.Label(self.canvas, text=self.lang.getText("debit_payments_select_yyyy"))
        self._tempDebitArrayItems.append(lblSelectYYY)
        lblSelectYYY.place(x=self._w * 0.25, y=self._h * 0.4)
        cmbxDebitYYYY = ttk.Combobox(self.canvas, state='readonly', width=6)
        self._tempDebitArrayItems.append(cmbxDebitYYYY)
        _path = self.manager.controller.pathController.getPathByCODE("ECONOMY_DEBIT")
        _get_yyyy_data = self.manager.controller.dependencies["debit_use_case_get_all_years_of_debits_active"].execute(_path)

        if _get_yyyy_data["success"] and _get_yyyy_data["qty"] > 0:
            cmbxDebitYYYY['values'] = _get_yyyy_data["data"]
            cmbxDebitYYYY.current(0)
            cmbxDebitYYYY.place(x=self._w * 0.49, y=self._h * 0.4)
            btnViewDebitsByYYYY = tk.Button(self.canvas, text=self.lang.getText("text_button_load"), command=lambda: self._drawDebitPaymentsHistoryOfDebits(cmbxDebitYYYY))
            self._tempDebitArrayItems.append(btnViewDebitsByYYYY)
            btnViewDebitsByYYYY.place(x=self._w * 0.6, y=self._h * 0.395)
        else:
            PopupView(self.master, self.manager, self.lang.getText("error_debit_not_fount_info"), "ERROR").render(500, 300)

    def _drawDebitPaymentsHistoryOfDebits(self, cmbxDebitYYYY):
        _YYYY = cmbxDebitYYYY.get()

        if not _YYYY:
            return
        
        _path = self.manager.controller.pathController.getPathByCODE("ECONOMY_DEBIT")
        _debitData = self.manager.controller.dependencies["debit_use_case_load_all_debits_peer_year"].execute(_path, _YYYY)

        if not _debitData["success"]:
            return
        
        _counter = 1
        H = self._h * 0.47
        X = self._w * 0.2
        dh = (H / 7) * 0.8
        dx = X / 4

        lblBannerConter = tk.Label(self.canvas, text=self.lang.getText("text_number"))
        self._tempDebitArrayItems.append(lblBannerConter)
        lblBannerConter.place(x=self._w * 0.12, y=H)

        lblBannerAmounth = tk.Label(self.canvas, text=self.lang.getText("text_amount"))
        self._tempDebitArrayItems.append(lblBannerAmounth)
        lblBannerAmounth.place(x=self._w * 0.17, y=H)

        lblBannerInterest = tk.Label(self.canvas, text=self.lang.getText("text_interest"))
        self._tempDebitArrayItems.append(lblBannerInterest)
        lblBannerInterest.place(x=self._w * 0.27, y=H)

        lblDeathLine = tk.Label(self.canvas, text=self.lang.getText("text_date_limit"))
        self._tempDebitArrayItems.append(lblDeathLine)
        lblDeathLine.place(x=self._w * 0.38, y=H)

        lblState = tk.Label(self.canvas, text=self.lang.getText("text_status"))
        self._tempDebitArrayItems.append(lblState)
        lblState.place(x=self._w * 0.53, y=H)

        lblActions = tk.Label(self.canvas, text=self.lang.getText("text_actions"))
        self._tempDebitArrayItems.append(lblActions)
        lblActions.place(x=self._w * 0.69, y=H)

        _debit_actions = self.lang.getText("debit_actions")

        for i in _debitData["data"]:
            _data = str(_debitData["data"][i]).split("\n")

            if len(_data) == 2 or len(_data) == 1:
                _data = _data[0]
                itterData = str(_data).split("|")
                UUID = itterData[0]
                _amounth = itterData[1]
                _interest = itterData[2]
                _deathline = itterData[3]
                _status = itterData[5]
            elif len(_data) > 2:
                UUID = str(_data[0]).split("|")[0]
                _amounth = str(_data[0]).split("|")[1]
                _amounth = float(_amounth)
                
                for itterDebitInfo in _data[1::]:
                    itterData = str(itterDebitInfo).split("|")
                    cash = itterData[1]
                    _amounth = _amounth + float(cash)
                    
                _interest = str(_data[0]).split("|")[2]
                _deathline = str(_data[0]).split("|")[3]
                _status = str(_data[0]).split("|")[5]
            else:
                continue

            # ONLY RENDER PENDING DEBITS
            if _status != self.lang.getText("debit_states")[0]:
                continue

            lblCounterDebit = tk.Label(self.canvas, text=str(_counter))
            self._tempDebitArrayItems.append(lblCounterDebit)
            lblCounterDebit.place(x=self._w * 0.12, y= H + (_counter * dh))

            lblAmounthDebit = tk.Label(self.canvas, text=f"${_amounth}")
            self._tempDebitArrayItems.append(lblAmounthDebit)
            lblAmounthDebit.place(x=self._w * 0.17, y= H + (_counter * dh))

            lblInterestdebit = tk.Label(self.canvas, text=f"{_interest} %")
            self._tempDebitArrayItems.append(lblInterestdebit)
            lblInterestdebit.place(x=self._w * 0.27, y= H + (_counter * dh))

            lblDeathLine = tk.Label(self.canvas, text=_deathline)
            self._tempDebitArrayItems.append(lblDeathLine)
            lblDeathLine.place(x=self._w * 0.38, y= H + (_counter * dh))

            lblStatus = tk.Label(self.canvas, text=_status)
            self._tempDebitArrayItems.append(lblStatus)
            lblStatus.place(x=self._w * 0.53, y= H + (_counter * dh))
            
            _counterDX = 0
            for a in _debit_actions:
                _itterDataButtons = str(a).split(":")
                _action_code = _itterDataButtons[0]
                _ico = _itterDataButtons[1]
                btnAction = tk.Button(self.canvas, text=_ico, command=lambda action=_action_code, UUID=UUID: self.on_debit_action(_debitData["data"], action, UUID))
                self._tempDebitArrayItems.append(btnAction)
                btnAction.place(x=self._w * 0.69 + (dx * _counterDX), y= H + (_counter * dh) - 2)
                _counterDX = _counterDX + 1

            _counter = _counter + 1

    # DEBITS HISTORY
    def drawDebitHistory(self):
        self.deleteDisplayedDrawOption()

        _path = self.manager.controller.pathController.getPathByCODE("ECONOMY_DEBIT")
        _data = self.manager.controller.dependencies["debit_use_case_get_all_debits_registered"].execute(_path)
        _data = self.manager.controller.dependencies["paginator_use_case"].execute(_data, self.current_page_debit_history, 8)

        if _data["success"] and _data["data"]:
            self._drawPageOfDebitHistory(_data)
        else:
            PopupView(self.master, self.manager, self.lang.getText("text_not_find"), "WARNING").render(500, 300)

    def _goToDebitHistoryPage(self, page):
        self.current_page_debit_history = page
        self.drawDebitHistory()

    def _drawPageOfDebitHistory(self, data):
        self.deleteDisplayedDrawOption()
        _data = data
        _counter = 1
        H = self._h * 0.43
        dh = (H / 7) * 0.8

        lblDebitHistBanner = tk.Label(self.canvas, text=self.lang.getText("debit_history_main_banner"))
        self._tempDebitArrayItems.append(lblDebitHistBanner)
        lblDebitHistBanner.place(x=self._w * 0.41, y=self._h * 0.38)

        lblDebitHistNr = tk.Label(self.canvas, text=self.lang.getText("text_number"))
        self._tempDebitArrayItems.append(lblDebitHistNr)
        lblDebitHistNr.place(x=self._w * 0.03, y=H)

        lblDebitAmount = tk.Label(self.canvas, text=self.lang.getText("text_amount"))
        self._tempDebitArrayItems.append(lblDebitAmount)
        lblDebitAmount.place(x=self._w * 0.07, y=H)

        lblDebitInterest = tk.Label(self.canvas, text=self.lang.getText("text_interest"))
        self._tempDebitArrayItems.append(lblDebitInterest)
        lblDebitInterest.place(x=self._w * 0.18, y=H)

        lblDebitHistoryDate = tk.Label(self.canvas, text=self.lang.getText("text_date"))
        self._tempDebitArrayItems.append(lblDebitHistoryDate)
        lblDebitHistoryDate.place(x=self._w * 0.28, y=H)

        lblDebitDeadLine = tk.Label(self.canvas, text=self.lang.getText("text_date_limit"))
        self._tempDebitArrayItems.append(lblDebitDeadLine)
        lblDebitDeadLine.place(x=self._w * 0.38, y=H)

        lblDebitDescription = tk.Label(self.canvas, text=self.lang.getText("text_description"))
        self._tempDebitArrayItems.append(lblDebitDescription)
        lblDebitDescription.place(x=self._w * 0.5, y=H)

        lblDebitStatus = tk.Label(self.canvas, text=self.lang.getText("text_status"))
        self._tempDebitArrayItems.append(lblDebitStatus)
        lblDebitStatus.place(x=self._w * 0.87, y=H)

        for itterDebit in _data["data"]:
            itterLblDebitHistNr = tk.Label(self.canvas, text=str(_counter))
            self._tempDebitArrayItems.append(itterLblDebitHistNr)
            itterLblDebitHistNr.place(x=self._w * 0.03, y=H + (dh * _counter))

            _tempMainData = str(_data["data"][itterDebit]).split("\n")
            _tempData = str(_tempMainData[0]).split("|")
            _interest = _tempData[2]
            _date = str(itterDebit).split(" ")
            _date = f"{_date[0]}/{_date[1]}/{_date[2]}"
            _deadDate = _tempData[3]
            _description = _tempData[4]
            _max_length = 42
            if len(_description) > _max_length:
                _description = _description[:_max_length - 3] + "..."
            _status = _tempData[5]
            _amount = float(_tempData[1])
                            
            if len(_tempMainData) > 1:
                for itterValueCash in _tempMainData[1::]:
                    _tempCash = str(itterValueCash).split("|")[1]
                    try:
                        _tempCash = float(_tempCash)
                        _amount = _amount + _tempCash
                    except:
                        continue

            if _amount <= 0:
                _amount = 0

            _amount = round(float(_amount), 2)
            itterLblDebitAmount = tk.Label(self.canvas, text=f"$ {_amount}")
            self._tempDebitArrayItems.append(itterLblDebitAmount)
            itterLblDebitAmount.place(x=self._w * 0.07, y=H + (dh * _counter))

            itterLblDebitInterest = tk.Label(self.canvas, text=f"{_interest}%")
            self._tempDebitArrayItems.append(itterLblDebitInterest)
            itterLblDebitInterest.place(x=self._w * 0.18, y=H + (dh * _counter))

            itterLblDebitHistoryDate = tk.Label(self.canvas, text=_date)
            self._tempDebitArrayItems.append(itterLblDebitHistoryDate)
            itterLblDebitHistoryDate.place(x=self._w * 0.28, y=H + (dh * _counter))

            itterLblDebitDeadLine = tk.Label(self.canvas, text=_deadDate)
            self._tempDebitArrayItems.append(itterLblDebitDeadLine)
            itterLblDebitDeadLine.place(x=self._w * 0.38, y=H + (dh * _counter))

            itterLblDebitDescription = tk.Label(self.canvas, text=_description)
            self._tempDebitArrayItems.append(itterLblDebitDescription)
            itterLblDebitDescription.place(x=self._w * 0.5, y=H + (dh * _counter))

            itterLblDebitStatus = tk.Label(self.canvas, text=_status)
            self._tempDebitArrayItems.append(itterLblDebitStatus)
            itterLblDebitStatus.place(x=self._w * 0.87, y=H + (dh * _counter))

            _counter = _counter + 1

        # Paginator Control
        _pagination = _data["pagination"]
        _current_page = _pagination["page"]
        _total_pages = _pagination["total_pages"]
        btnPreviousPage = tk.Button(self.canvas, text="<<", command=lambda: self._drawPageOfDebitHistoryPreviousPage(_data))
        self._tempDebitArrayItems.append(btnPreviousPage)
        btnPreviousPage.place(x=self._w * 0.3, y=self._h * 0.9)
        _text_paginator = self.lang.getText("text_paginator")
        _text_paginator = str(_text_paginator).replace("<INDEX>", str(_current_page))
        _text_paginator = str(_text_paginator).replace("<TOTAL>", str(_total_pages))
        lblTotalIndexPages = tk.Label(self.canvas, text=_text_paginator)
        self._tempDebitArrayItems.append(lblTotalIndexPages)
        lblTotalIndexPages.place(x=self._w * 0.425, y=self._h * 0.9)
        btnNextPage = tk.Button(self.canvas, text=">>", command=lambda: self._drawPageOfDebitHistoryNextPage(_data))
        self._tempDebitArrayItems.append(btnNextPage)
        btnNextPage.place(x=self._w * 0.6, y=self._h * 0.9)
        # Paginator Control

    def _drawPageOfDebitHistoryPreviousPage(self, data):
        pagination = data["pagination"]

        if pagination["has_prev"]:
            previous_page = pagination["page"] - 1
            self._goToDebitHistoryPage(previous_page)

    def _drawPageOfDebitHistoryNextPage(self, data):
        pagination = data["pagination"]

        if pagination["has_next"]:
            next_page = pagination["page"] + 1
            self._goToDebitHistoryPage(next_page)
    # DEBITS HISTORY

    def deleteDisplayedDrawOption(self):
        for widget in self._tempDebitArrayItems:
            widget.destroy()
        self._tempDebitArrayItems.clear()

    def saveDebit(self, txtAmounth, txtDebitInterest, txtDeadLine, txtDebitDescription):
        _amounth = txtAmounth.get()
        _debitInterest = txtDebitInterest.get()
        _deadLine = txtDeadLine.get()
        _description = txtDebitDescription.get("1.0", tk.END)

        if self.validateDebitFields(_amounth, _debitInterest, _deadLine, _description):
            _path = self.manager.controller.pathController.getPathByCODE("ECONOMY_DEBIT_CURRENT_YYYY")
            _timeStamp = str(self.manager.controller.utils["time_util"].getTimeStamp())
            _currentTime = str(self.manager.controller.utils["time_util"].getCurrentHHMMSS()).replace(":", " ")
            _path = F"{_path}{_timeStamp} {_currentTime}.csv"

            _description = str(_description).replace("\n", " ")
            _debit_states = self.lang.getText("debit_states")
            data = f"{_amounth}|{_debitInterest}|{_deadLine}|{_description}|{_debit_states[0]}"

            _status = self.manager.controller.dependencies["debit_use_case_save_report"].execute(_path, data)

            if _status:
                PopupView(self.master, self.manager, self.lang.getText("ok_economy_save_report"), "SAVE").render(500, 300)
                _path = self.manager.controller.pathController.getPathByCODE("USAGES")
                YYYY = self.manager.controller.utils["time_util"].getCurrentYYYY()
                typeUsage = "debit"
                timeStamp = f"{self.manager.controller.utils["time_util"].getTimeStamp()} {self.manager.controller.utils["time_util"].getCurrentHHMMSS()}"
                
                self.manager.controller.dependencies["usage_use_case_save"].execute(_path, YYYY, typeUsage, timeStamp)
            else:
                PopupView(self.master, self.manager, self.lang.getText("error_debit_save_app"), "ERROR").render(500, 300)
        else:
            PopupView(self.master, self.manager, self.lang.getText("error_debit_save"), "ERROR").render(500, 300)

    def on_debit_action(self, debit_data, action, UUID):
        _debit_actions = self.lang.getText("debit_actions")
        _debit_actions = [str(x).split(":")[0] for x in _debit_actions]

        if action == _debit_actions[0]:
            self.viewDebit(debit_data, UUID)
        elif action == _debit_actions[1]:
            self.paymentDebit(debit_data, UUID)
        elif action == _debit_actions[2]:
            self.payDebit(debit_data, UUID)
    def viewDebit(self, debit_data, UUID):
        filename, value = (lambda data, uuid: next(((k, v) for k, v in data.items() if v.startswith(uuid)), (None, None)))(debit_data, UUID)
        
        if filename and value:
            _template = self.lang.getText("debit_view_template")
            _data = str(value).split("|")
            _UUID = _data[0]
            _debit_value = _data[1]
            _debit_interest = _data[2]

            _debit_total = _debit_value
            if float(_debit_interest) > 0:
                _debit_total = float(_debit_total) * (1 + (float(_debit_interest)/100))
                _debit_total = round(_debit_total, 2)
                _debit_total = str(_debit_total)

            _debit_deadline = _data[3]
            _debit_description = _data[4]
            _debit_status = _data[5]

            _template = str(_template).replace("<UUID>", _UUID)
            _template = str(_template).replace("<DEBIT-TOTAL>", _debit_total)
            _template = str(_template).replace("<DEBIT-AMOUNT>", _debit_value)
            _template = str(_template).replace("<DEBIT-DESCRIPTION>", _debit_description)
            _template = str(_template).replace("<DEBIT-INTEREST>", _debit_interest)
            _template = str(_template).replace("<DEBIT-LIMIT>", _debit_deadline)

            PopupView(self.master, self.manager, _template, f"DEBIT: {_debit_status}").render(500, 300)

    def paymentDebit(self, debit_data, UUID):
        filename, value = (lambda data, uuid: next(((k, v) for k, v in data.items() if v.startswith(uuid)), (None, None)))(debit_data, UUID)
        
        if filename and value:
            _data = str(value).split("|")
            _debit_value = _data[1]
            _title = self.lang.getText("debit_payment_title")
            _message = self.lang.getText("debit_payment_message")

            _message = str(_message).replace("<UUID>", UUID)
            _message = str(_message).replace("<DEBIT-TOTAL>", _debit_value)

            payment_view = PopupInputView(self.master, self.manager, _message, _title, "number").render(380, 220)
            if payment_view is None:
                return
            
            _YYYY = str(filename).split(" ")[0]
            _path = self.manager.controller.pathController.getPathByCodeAndYYYY("ECONOMY_DEBIT", _YYYY)
            _path = f"{_path}{filename}"
            _YYYYMMDD = self.manager.controller.utils["time_util"].getTimeStamp()
            _YYYYMMDD = str(_YYYYMMDD).replace(" ", "/")
            _statusComment = self.lang.getText("debit_comment_payment")
            amount = float(payment_view)
            
            _status = self.manager.controller.dependencies["debit_use_case_make_debit_payment"].execute(_path, value, amount, _YYYYMMDD, _statusComment)

            if _status:
                PopupView(self.master, self.manager, self.lang.getText("debit_payment_ok_new_register"), "UPDATE").render(500, 300)
                _path = self.manager.controller.pathController.getPathByCODE("USAGES")
                YYYY = self.manager.controller.utils["time_util"].getCurrentYYYY()
                typeUsage = "debit"
                timeStamp = f"{self.manager.controller.utils["time_util"].getTimeStamp()} {self.manager.controller.utils["time_util"].getCurrentHHMMSS()}"
                
                self.manager.controller.dependencies["usage_use_case_save"].execute(_path, YYYY, typeUsage, timeStamp)
            else:
                PopupView(self.master, self.manager, self.lang.getText("error_debit_save_app"), "ERROR").render(500, 300)

    def payDebit(self, debit_data, UUID):
        filename, value = (lambda data, uuid: next(((k, v) for k, v in data.items() if v.startswith(uuid)), (None, None)))(debit_data, UUID)

        if filename and value:
            _template = self.lang.getText("debit_pay_template")
            _data = str(value).split("|")
            _UUID = _data[0]
            _debit_value = _data[1]
            _debit_status = _data[5]

            _template = str(_template).replace("<UUID>", _UUID)
            _template = str(_template).replace("<DEBIT-TOTAL>", _debit_value)

            confirm_view = PopupConfirmView(self.master, self.manager, _template, f"DEBIT: {_debit_status}")
            user_choice = confirm_view.render(400, 200)

            if user_choice:
                _YYYY = str(filename).split(" ")[0]
                _path = self.manager.controller.pathController.getPathByCodeAndYYYY("ECONOMY_DEBIT", _YYYY)
                _path = f"{_path}{filename}"
                _YYYYMMDD = self.manager.controller.utils["time_util"].getTimeStamp()
                _YYYYMMDD = str(_YYYYMMDD).replace(" ", "/")
                _statusComment = self.lang.getText("debit_comment_pay")
                _payState = self.lang.getText("debit_states")[1]
                _status = self.manager.controller.dependencies["debit_use_case_pay_debit"].execute(_path, value, _YYYYMMDD, _statusComment, _payState)

                if _status:
                    PopupView(self.master, self.manager, self.lang.getText("ok_debit_payment"), "UPDATE").render(500, 300)
                    _path = self.manager.controller.pathController.getPathByCODE("USAGES")
                    YYYY = self.manager.controller.utils["time_util"].getCurrentYYYY()
                    typeUsage = "debit"
                    timeStamp = f"{self.manager.controller.utils["time_util"].getTimeStamp()} {self.manager.controller.utils["time_util"].getCurrentHHMMSS()}"
                    
                    self.manager.controller.dependencies["usage_use_case_save"].execute(_path, YYYY, typeUsage, timeStamp)
                else:
                    PopupView(self.master, self.manager, self.lang.getText("error_debit_save_app"), "ERROR").render(500, 300)
            else:
                PopupView(self.master, self.manager, self.lang.getText("text_user_cancelled"), "Cancel").render(500, 300)

    def validateDebitFields(self, txtAmounth, txtDebitInterest, txtDeadLine, txtDebitDescription):
        try:
            if int(txtAmounth) <= 0:
                return False
            
            if float(txtDebitInterest) < 0 or float(txtDebitInterest) > 100:
                return False
            
            if not self.stringProcesor.validateTXT(txtDebitDescription):
                return False
            
            if not self.stringProcesor.validateTXT(txtDeadLine):
                return False

            return True
        except:
            return False
        
    # DEBITS

    # SUMMARY
    def drawSummaryOption(self):
        self.btnMainMenu = tk.Button(self.canvas, text=self.lang.getText("text_main_menu"), command=self.showMainMenuFromBtn)
        self.destroyOption()
        _options = self.lang.getText("economy_options_summary")

        _total_butons = len(_options)

        if _total_butons == 0:
            return

        for itterSummaryOptionText in _options:
            btn = tk.Button(self.canvas, text=itterSummaryOptionText, command=lambda opt=itterSummaryOptionText: self.drawSummaryInternalInterfaceOption(_options, opt))
            self.btns.append(btn)

        btn_height = self.btns[0].winfo_reqheight()
        spacing = btn_height * 0.5
        total_height = _total_butons * btn_height + (_total_butons - 1) * spacing
        start_y = (self._h - total_height) / 2

        for idx, btn in enumerate(self.btns):
            btn_width = btn.winfo_reqwidth()
            x_pos = (self._w - btn_width) / 12
            y_pos = start_y + idx * (btn_height + spacing)
            btn.place(x=x_pos, y=y_pos)



    def drawSummaryInternalInterfaceOption(self, options, opt):
        print(options)
        print(opt)
        if opt == options[0]:
            pass
        elif opt == options[0]:
            pass
        elif opt == options[0]:
            pass
        elif opt == options[0]:
            pass

    def drawBtnBackToMainMenu(self):
        self.btnMainMenu.place(x=self._w*0.4, y=self._h*0.2)

    def showMainMenuFromBtn(self):
        self.btnMainMenu.destroy()
        self.destroyOption()
        _options = self.lang.getText("economy_options")
        self.renderButons(_options, self._w, self._h)

    def destroyOption(self):
        for widget in self._tempCurrentElementsOptions:
            widget.destroy()
        self._tempCurrentElementsOptions.clear()

        for btn in self.btns:
            btn.destroy()
        self.btns.clear()
    # SUMMARY

    # Search
    def drawSearchOption(self):
        _itemsDiplayed = 10
        lblSearchEconomyMoviments = tk.Label(self.canvas, text=self.lang.getText("search_economy_main_title"))
        self._tempCurrentElementsOptions.append(lblSearchEconomyMoviments)
        lblSearchEconomyMoviments.place(x=self._w*0.36, y=self._h*0.25)

        txtConcepToSearch = tk.Entry(self.canvas, width=35 ,fg="gray")
        txtConcepToSearch.insert(0, self.lang.getText("search_economy_help_text_entry_concept"))
        txtConcepToSearch.bind("<FocusIn>", lambda e, entry=txtConcepToSearch: self._clear_placeholder_economy_search_moviments_concept(entry))
        txtConcepToSearch.bind("<FocusOut>", lambda e, entry=txtConcepToSearch: self._add_placeholder_economy_search_moviments_concept(entry))
        self._tempCurrentElementsOptions.append(txtConcepToSearch)
        txtConcepToSearch.place(x=self._w*0.06, y=self._h*0.32)

        lblDateInit = tk.Label(self.canvas, text=self.lang.getText("text_init_date"))
        self._tempCurrentElementsOptions.append(lblDateInit)
        lblDateInit.place(x=self._w*0.4, y=self._h*0.32)

        txtDateInit = tk.Entry(self.canvas, width=14, fg="gray")
        txtDateInit.insert(0, self.lang.getText("text_format_date"))
        txtDateInit.bind("<FocusIn>", lambda e, entry=txtDateInit: self._open_date_popup(entry))
        self._tempCurrentElementsOptions.append(txtDateInit)
        txtDateInit.place(x=self._w*0.52, y=self._h*0.32)

        lblDateEnd = tk.Label(self.canvas, text=self.lang.getText("text_final_date"))
        self._tempCurrentElementsOptions.append(lblDateEnd)
        lblDateEnd.place(x=self._w*0.66, y=self._h*0.32)

        txtDateEnd = tk.Entry(self.canvas, width=14, fg="gray")
        txtDateEnd.insert(0, self.lang.getText("text_format_date"))
        txtDateEnd.bind("<FocusIn>", lambda e, entry=txtDateEnd: self._open_date_popup(entry))
        self._tempCurrentElementsOptions.append(txtDateEnd)
        txtDateEnd.place(x=self._w*0.78, y=self._h*0.32)

        txtSearchResult = tk.Text(self.canvas, width=74, height=18, wrap="word")
        self._tempCurrentElementsOptions.append(txtSearchResult)
        txtSearchResult.place(x=self._w*0.06, y=self._h*0.44)

        btnSearch = tk.Button(self.canvas, text=self.lang.getText("text_button_search"), width=20, command=lambda :self.searchEconomyMoviments(_itemsDiplayed, txtConcepToSearch, txtDateInit, txtDateEnd, txtSearchResult))
        self._tempCurrentElementsOptions.append(btnSearch)
        btnSearch.place(x=self._w*0.38, y=self._h*0.38)

    def _clear_placeholder_economy_search_moviments_concept(self, entry):
        if entry.get() == self.lang.getText("search_economy_help_text_entry_concept"):
            entry.delete(0, tk.END)
            entry.config(fg="black")
    def _add_placeholder_economy_search_moviments_concept(self, entry):
        if not entry.get():
            entry.insert(0, self.lang.getText("search_economy_help_text_entry_concept"))
            entry.config(fg="gray")

    def _clear_placeholder_economy_search_moviments_date(self, entry):
        if entry.get() == self.lang.getText("text_format_date"):
            entry.delete(0, tk.END)
            entry.config(fg="black")
    def _add_placeholder_economy_search_moviments_date(self, entry):
        if not entry.get():
            entry.insert(0, self.lang.getText("text_format_date"))
            entry.config(fg="gray")

    def _open_date_popup(self, entry):
        current_value = entry.get().strip()

        if current_value == "" or current_value == self.lang.getText("text_format_date"):
            popup = PopupDateInputView(self.master, self.manager.controller.utils["time_util"], self.manager, self.lang.getText("text_insert_date"), self.lang.getText("text_date"))

            selected_date = popup.render(420, 220)
            if selected_date is not None and str(selected_date).strip() != "":
                entry.delete(0, tk.END)
                entry.insert(0, selected_date)
                entry.config(fg="black")
            else:
                self._add_placeholder_economy_search_moviments_date(entry)
                self.master.focus_set()

    def searchEconomyMoviments(self, itemsDiplayed, txtConcepToSearch, txtDateInit, txtDateEnd, txtSearchResult):
        _concept = txtConcepToSearch.get()
        _dateInit = txtDateInit.get()
        _dateEnd = txtDateEnd.get()

        base_path = self.manager.controller.pathController.getPathByCODE("ECONOMY")
        keyword = ""
        initDate = ""
        finalDate = ""
        _totalCashIn = 0
        _totalCashOut = 0
        
        if self.stringProcesor.validateTXT(_concept) and _concept != self.lang.getText("search_economy_help_text_entry_concept"):
            keyword = _concept

        if self.stringProcesor.validateTXT(_dateInit) and _dateInit != self.lang.getText("text_format_date"):
            initDate = _dateInit

        if self.stringProcesor.validateTXT(_dateEnd) and _dateEnd != self.lang.getText("text_format_date"):
            finalDate = _dateEnd

        _data = self.manager.controller.dependencies["economy_use_case_get_all_info"].execute(base_path, keyword, initDate, finalDate)

        if _data["success"] and _data["qty"] > 0:
            txtSearchResult.delete("1.0", "end")
            
            txt = ""
            _counterInfo = 0
            for itterDataEconomy in _data["data"]:
                _dataSplitted = str(_data["data"][itterDataEconomy]).split("|")
                _type = _dataSplitted[3]

                if _type == "TACCOUNT":
                    _DATE_TACCOUNT = _dataSplitted[0]
                    _dateTAccountSplitted = str(_DATE_TACCOUNT).split("/")
                    YYYY = _dateTAccountSplitted[0]
                    MM = _dateTAccountSplitted[1]
                    DD = _dateTAccountSplitted[2]
                    if len(str(DD)) == 1:
                        DD = f"0{DD}"

                    _MM_NUMBER = 0
                    for itterMName in self.lang.getText("month_names"):
                        if MM == itterMName:
                            break
                        _MM_NUMBER = _MM_NUMBER + 1

                    _MM_NUMBER = _MM_NUMBER + 1
                    if len(str(_MM_NUMBER)) == 1:
                        _MM_NUMBER = f"0{_MM_NUMBER}"

                    _SIGN = ""
                    if _dataSplitted[4] == "DEBIT":
                        _totalCashOut = _totalCashOut + float(_dataSplitted[2])
                        _SIGN = "-"

                    if _dataSplitted[4] == "CREDIT":
                        _totalCashIn = _totalCashIn + float(_dataSplitted[2])
                        _SIGN = "+"

                    prettyDate = f"{YYYY}/{_MM_NUMBER}/{DD}"
                    prettyConcept = self.manager.controller.utils["string_procesor"].prettyText(34, _dataSplitted[1])
                    prettyMoney = self.manager.controller.utils["string_procesor"].prettyCurrency(_dataSplitted[2])
                    
                    _data["data"][itterDataEconomy] = f"{prettyDate}|{prettyConcept}|{_SIGN}{prettyMoney}|{_dataSplitted[3]}|{_dataSplitted[4]}"
                    _counterInfo = _counterInfo + 1
                elif _type == "DEBIT":
                    _date = _dataSplitted[0]
                    _dateArr = str(_date).split("/")
                    YYYY = _dateArr[0]
                    MM = _dateArr[1]
                    if len(str(MM)) == 1:
                        MM = f"0{MM}"
                    DD = _dateArr[2]
                    if len(str(DD)) == 1:
                        DD = f"0{DD}"
                    prettyDate = f"{YYYY}/{MM}/{DD}"
                    prettyConcept = self.manager.controller.utils["string_procesor"].prettyText(34, _dataSplitted[1])
                    prettyMoney = self.manager.controller.utils["string_procesor"].prettyCurrency(_dataSplitted[2])
                    _totalCashOut = _totalCashOut + float(_dataSplitted[2])

                    _data["data"][itterDataEconomy] = f"{prettyDate}|{prettyConcept}|-{prettyMoney}|{_dataSplitted[3]}|{_dataSplitted[4]}"
                    _counterInfo = _counterInfo + 1
                # DISPLAY
                txt = txt + _data["data"][itterDataEconomy] + "\n"

            txt = txt + "*"*74 + "\n"
            txt = txt + "TOTAL IN:  " + f"{_totalCashIn}" + "\n"
            txt = txt + "TOTAL OUT: " + f"{_totalCashOut}" + "\n"
            txt = txt + "."*74 + "\n"
            txt = txt + "TOTAL DATA: " + f"{_counterInfo}. " + "Elements Detected.\n"
            txtSearchResult.insert("1.0", txt)
    # Search
