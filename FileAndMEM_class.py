# -*- coding: utf-8 -*-
"""
Created on Tue Aug 29 14:36:26 2023

@author: kmutnb
"""

class Moneyset:
    def __init__(self,mID="",name="",value=0,qty=0):
        """ Constructor Method to create Moneyset instance """
        self.ID = mID
        self.name = name
        self.value = value
        self.qty = qty

    def __str__(self):
        return f'{self.ID:3} {self.name:20} {self.value:4d} {self.qty:4d}'

    def showTotalValue(self):
        """ show value*qty Method """
        return (self.value*self.qty)

class Goodset:
    def __init__(self,code="",name="",unitp=0,qty=0):
        """ Constructor Method to create Goodset instance """
        self.code = code
        self.name = name
        self.unitp = unitp
        self.qty = qty        

    def __str__(self):
        return f'{self.code:3} {self.name:20} {self.unitp:4d} {self.qty:4d}'

    def showGoodsDetail(self):
        """ show Detail of Goodset Method """
        print(self.code,self.name,self.unitp,self.qty)

def goodsToMem():
    """ Read goods.txt file to goodsMem """
    fin = open('Goods.txt', 'r')

    gMem = []    
    with fin:
        for gRecord in fin:
            gNo, gName, gPrice, gQty = gRecord.split()
            gMem.append( Goodset(gNo,gName,int(gPrice),int(gQty)) )
            
    return gMem

def MemToGoods(gMem) :
    fout = open('Goods.txt' , 'w')
    lengMem = len(gMem)
    with fout : 
        for i in range (lengMem) :
            fout.write(f'{gMem[i]}\n')
    fout.close()
    return

def showAllGoogsMem(gMem):
    """ Show All GoogsMem """
    sumA = 0    
    for oneGMem in gMem:
        totAmt = oneGMem.unitp * oneGMem.qty
        sumA += totAmt
        print(f'{oneGMem.code:2} {oneGMem.name:20} {oneGMem.unitp:4} {oneGMem.qty:4}')
    return sumA

def walletToMem():
    """ Read wallet.txt file to walletMem """
    fin = open('Wallet.txt', 'r')

    wlMem = []
    with fin:
        for wlRecord in fin:
            wID, wName, wValue, wQty = wlRecord.split()
            wlMem.append( Moneyset(wID,wName,int(wValue),int(wQty)) )
            
    return wlMem

def MemToWallet(wlMem) :
    fout = open('Wallet.txt' , 'w')
    lengMem = len(wlMem)
    with fout : 
        for i in range (lengMem) :
            fout.write(f'{wlMem[i]}\n')
    fout.close()
    return

def walletToInitCashMem():
    """ Read wallet.txt file to Cash Mem """
    fin = open('Wallet.txt', 'r')

    cashMem = []
    with fin:
        for chRec in fin:
            chID, chName, chValue, chQty = chRec.split()
            chQty = '0'
            cashMem.append( Moneyset(chID,chName,int(chValue),int(chQty)) )
    return cashMem

def showAllWalletMem(wlMem):
    """ Show All walletMem """
    sumA = 0
    for oneWLMem in wlMem:
        totAmt = oneWLMem.value * oneWLMem.qty
        sumA += totAmt
        print(f'{oneWLMem.ID:2} {oneWLMem.name:20} {oneWLMem.value:4} {oneWLMem.qty:4}')
    return sumA

def inputAllWalletMemQty(wlMem):
    """ Enter All walletMem Qty """
    with open('Wallet.txt', 'w') as fout :     
        for i in range(1,len(wlMem)):
            newQty = input(f'\n{wlMem[i].ID},{wlMem[i].name},{wlMem[i].value},\nQty = {wlMem[i].qty} <none> = ')
            if (newQty == ''):
                newQty = wlMem[i].qty
            else:
                newQty = int(newQty)
                
            wlMem[i].qty = newQty
            fout.write(f'{wlMem[i].ID:2} {wlMem[i].name:20} {wlMem[i].value:4} {wlMem[i].qty:4}\n')


    return wlMem

def inputAllGoodsMemQty(gMem):
    """ Enter All Goods Qty """
    i = 0
    with open('Goods.txt', 'w') as fout :
     for i in range (1,len(gMem)) : 
        newQty = input(f'\n{gMem[i].code},{gMem[i].name},{gMem[i].unitp}\nQty = {gMem[i].qty} <none> = ')
        if (newQty == ''):
            newQty = gMem[i].qty
        else:
            newQty = int(newQty)
            
        gMem[i].qty = newQty
        fout.write(f'{gMem[i].code:2} {gMem[i].name:20} {gMem[i].unitp:4} {gMem[i].qty:4}\n')
        i += 1

    return gMem

def buyGoodsItem(gId,gMem):
    """ """
    gbuy = gMem[gId]
    return gbuy
    
# if __name__ == '__main__':
#     goodsMem = goodsToMem()
#     goodMem = inputAllGoodsMemQty(goodsMem)
#     totalGoodValue = showAllGoogsMem(goodsMem)
    
