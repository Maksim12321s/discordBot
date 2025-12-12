

class Command:
    ALL = "ALL"
    def __init__(self, accessList, name, func, userList, rolesList, sec):
        self.__access = [] + accessList
        self.__name = name
        self.__func = func
        self.__userList = [] + userList
        self.__rolesList = [] + rolesList
        self.__Secret = sec


    def IsCommandSecret(self):
        return self.__Secret
    
    def IsChatValid(self,chat):
        if self.__access[0] == self.ALL:
            return True
        elif chat in self.__access:
            return True
        else:
            return False
    def IsUserValid(self, user):
        if self.__userList[0] == self.ALL:
            return True
        elif user in self.__userList:
            return True
        else:
            return False
    
    def IsRoleValid(self, role):
        if self.__rolesList[0] == self.ALL:
            return True
        else:
            for i in self.__rolesList:
                if i in role:
                    return True
        return False
    

    def IsValid(self,chat,user,role):
        return self.IsChatValid(chat) and self.IsRoleValid(role) and self.IsUserValid(user)
    

    def getName(self):
        return self.__name
    
    def getFunc(self):
        return self.__func
    
    def getUserList(self):
        return self.__userList
    
    def getRolesList(self):
        return self.__rolesList
    
    def getChatLists(self):
        return self.__access
    

    def AddChat(self, chat):
        if chat == self.ALL:
            self.__access.clear()
            self.__access.append(self.ALL)
        elif(self.__access[0] == self.ALL):
            self.__access.clear()
            self.__access.append(chat)
        else:
            self.__access.append(chat)
        return
    
    def AddUser(self, user):
        if user == self.ALL:
            self.__userList.clear()
            self.__userList.append(self.ALL)
        elif(self.__userList[0] == self.ALL):
            self.__userList.clear()
            self.__userList.append(user)
        else:
            self.__userList.append(user)
        return
    
    def AddRole(self, role):
        if role == self.ALL:
            self.__rolesList.clear()
            self.__rolesList.append(self.ALL)
        elif(self.__rolesList[0] == self.ALL):
            self.__rolesList.clear()
            self.__rolesList.append(role)
        else:
            self.__rolesList.append(role)
        return
    
    