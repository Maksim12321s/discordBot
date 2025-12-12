import sqlite3

class ValheimBDManager:
    def __init__(self,name):
        self.conn = sqlite3.connect(name)
        self.db_name = name
    
    def AddPortal(self,name):
        cursor = self.conn.cursor()
        cursor.execute("insert into PortalsValh (name) values (?)",(name,))
        self.conn.commit()
    def DeletePortal(self, name):
        cursor = self.conn.cursor()
        portal = cursor.execute("select name from PortalsValh where name=?",(name,))
        if portal.fetchone() is not None:
            cursor.execute("delete from PortalsValh where name=?",(name,))
        self.conn.commit()
    def GetPortalsQuantity(self):
        cur = self.conn.cursor()
        kol = cur.execute("select count(*) from PortalsValh")
        return kol.fetchone()
    def GetAllPortals(self):
        cur = self.conn.cursor()
        portals = cur.execute("select name from PortalsValh")
        return portals.fetchall()
    def IsPortalExist(self,name):
        cur = self.conn.cursor()
        portal = cur.execute("select name from PortalsValh where name=?",(name,))
        return (portal.fetchone() is not None)
    def AddNiggaCount(self,s):
        cur = self.conn.cursor()
        count = cur.execute("select count from NwordCounter")
        count = count.fetchall()[0][0]
        print(count)
        cur.execute("update NwordCounter set count=?",((count+s),))
        self.conn.commit()
    def GetNiggaCount(self):
        cur = self.conn.cursor()
        count = cur.execute("select count from NwordCounter")
        return count.fetchall()[0][0]
    def __del__(self):
        self.conn.close()