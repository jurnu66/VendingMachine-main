# -*- coding: utf-8 -*-
"""
Created on Tue Aug 29 14:36:26 2023
@author: kmutnb
"""
import FileAndMEM_class as FMC
import os
import msvcrt
def clearScreen ():
    """ clear window screen """
    os.system('cls')
    return
def raw_input (imax=1,prompt='\npress any key '):
    """ raw input """
    print(f'{prompt}',end='')
    sp  = bytes(' ',   'utf-8')
    mvl = bytes(chr(8),'utf-8')
    p   = bytes('*',   'utf-8')
    sstr = ''
    iloop = True
    i = 0
    while (iloop):
        c = msvcrt.getch()
        if ord(c) == 8:
            i -= 1
            msvcrt.putch(mvl)
            msvcrt.putch(sp)
            msvcrt.putch(mvl)
            sstr = sstr[0:-1]
        elif ord(c) == 13:
            iloop = False
        else:
            msvcrt.putch(c)
            sstr += chr(ord(c))
            i += 1
        if i >= imax:
            iloop = False
    return sstr
def getPWD (imax=20,csh='*'):
    """ get password """
    cpwd = bytes(csh,  'utf-8')
    sp  = bytes(' ',   'utf-8')
    mvl = bytes(chr(8),'utf-8')
    p   = bytes('*',   'utf-8')
    sstr = ''
    iloop = True
    i = 0
    while (iloop):
        c = msvcrt.getch()
        if ord(c) == 8:
            i -= 1
            msvcrt.putch(mvl)
            msvcrt.putch(sp)
            msvcrt.putch(mvl)
            sstr = sstr[0:-1]
        elif ord(c) == 13:
            iloop = False
        else:
            msvcrt.putch(cpwd)
            sstr += chr(ord(c))
            i += 1
        if i >= imax:
            iloop = False
    return sstr
def getMainMenu():
    """ get Main Menu """
    clearScreen()
    print(f'=====================')
    print(f'      Main MENU      ')
    print(f'=====================')
    print(f' 1. Buy Menu    <b>')
    print(f' 2. Maintenance <m>')
    print(f' 3. Shutdown    <s>')
    print(f'=====================')
    
    chList = ['b','m','s']
    ch = raw_input (1,'\nSelect <b, m, s> = ')
    while (ch not in chList):
        ch = raw_input (1,'\nPlease Select <b, m, s> = ')
    return ch
    
def getBuyGoodsMenu(gMem):
    """ get Buy Goods Menu """
    clearScreen()
    print(f'----------------------------------------')
    print(f"    Goods Name          Price  Q'ty     ")
    print(f'----------------------------------------')
    chList = ['e']
    for i in range(1,12):
        if gMem[i].qty > 0:
            print (f'{gMem[i].code:3} {gMem[i].name:20} {gMem[i].unitp:4} {gMem[i].qty:4}   <{i}>')
            chList.append(f'{i}')
        else:
            print (f'{gMem[i].code:3} {gMem[i].name:20} {gMem[i].unitp:4} {" ":4}')
        
    print(f'----------------------------------------')    
    print(f'End select    <e>')
    #chList = ['1','2','3','4','5','6','7','8','9','e']
    
    ch = raw_input (2,'\nSelect = ')
    
    while (ch not in chList):
        ch = raw_input (2,'\nPlease Select = ')
    
    return ch
def showAllValueMoney(mMem):
    """ return all Value of Moneyset"""
    totalMoney = 0
    mMemSize = len(mMem)
    for i in range (mMemSize):
        totalMoney += mMem[i].showTotalValue()
        
    return totalMoney   

def getCashIn(gbuy,mMem):
    """ get Cash In """
    clearScreen ()
    totalValueMoney = showAllValueMoney(mMem)
    balanceValue = gbuy.unitp - totalValueMoney
    print(f'Buy Goods [{gbuy.name}] price = {gbuy.unitp}')
    print(f'Cash In = {totalValueMoney}  remaind = {balanceValue}')
    print(f'----------------------------------------')
    print(f"    Money Menu          Value  Q'ty     ")
    print(f'----------------------------------------')
    
    chList = ['c']
    for i in range(1,10):
        if mMem[i].qty >= 0:
            print (f'{mMem[i].ID:3} {mMem[i].name:20} {mMem[i].value:4} {mMem[i].qty:4}   <{i}>')
            chList.append(f'{i}')
        else:
            print (f'{mMem[i].ID:3} {mMem[i].name:20} {mMem[i].unitp:4} {" ":4}')
   
    print(f'----------------------------------------')    
    print(f'Cancel select    <c>')
    
    #chList = ['1','2','3','4','5','6','7','8','9','e']
    ch = raw_input (1,'\nSelect = ')   
    while (ch not in chList):
        ch = raw_input (1,'\nPlease Select = ')
    return ch

def getCashInMenu(gbuy,gMem):
    """ get Cash In Menu """
    cashMem = FMC.walletToInitCashMem()      # create cashMem same as wMem
    ch = getCashIn(gbuy,cashMem)   
                                      
    if ch != 'c':
     cashMem[int(ch)].qty += 1
    totalMoney = showAllValueMoney(cashMem)
    while (ch != 'c') and (totalMoney < gbuy.unitp):
        ch = getCashIn(gbuy,cashMem)
        if ch != 'c':
            cashMem[int(ch)].qty += 1           
            totalMoney = showAllValueMoney(cashMem)
    change = totalMoney - gbuy.unitp

    if(change < 0) :
        change = 0
    if ch != 'c':
        for gooditem in range(len(gMem)):
            if gMem[gooditem].code == gbuy.code:  # Assuming 'code' is the unique identifier of the goods
                selected_goods = gooditem
        if selected_goods is not None: 
            gMem[selected_goods].qty -= 1  # Decrease the quantity of the selected goods by 1

    return ch,cashMem,change,gMem

def mainTenanceMenu():
    "stock and money"

    clearScreen()
    print(f'=====================')
    print(f'   Maintenance MENU  ')
    print(f'=====================')
    print(f' 1.Update products  <p>')
    print(f' 2.Update Money     <b>')
    print(f' 3.back to menu     <t>')
    print(f'=====================')

    chList = ['p','b','t'] # คำตอบที่ต้องการ
    ch = raw_input (1,'\nSelect <p, b, t> = ') # การตอบคำถาม
    while (ch not in chList): # ตรวจคำตอบ
        ch = raw_input (1,'\nPlease Select <p ,b, t> = ') # ตอบแก้
    
    return ch

def ChangeMenu (bn_cn,change,gbuy):
    """get chang menu"""
    clearScreen() 
    cgMem = bn_cn
    print(f'------------------------------------')
    print(f'          Change Menu               ')
    print(f'   Your change   is {change} Baht   ')
    print(f'   Your Iteme    is {gbuy.name}     ')
    print(f'------------------------------------')
    for i in range(1,10):
        if(cgMem[i].qty > 0)  :
         print (f'{cgMem[i].ID:3} {cgMem[i].name:20} {cgMem[i].value:4} {cgMem[i].qty:4}')

    print(f'-------------------------------------')    
    print(f'Thank you for supporting the product')
    print(f'-------------------------------------') 
    return

def Change_money(wMem,change):
    ''' bn1000,bn500,bn100,bn50,bn20,cn10,cn5,cn2,cn1'''
    Awallet = wMem
    bn_cn = FMC.walletToInitCashMem()
    while change > 0:
        if change >= 1000 and Awallet[9] > 0:
            bn_cn[9].qty = bn_cn[9].qty+1
            change = change-1000
            Awallet[9].qty = Awallet[9]-1
        elif change >= 500 and Awallet[8].qty > 0:
            bn_cn[8].qty = bn_cn[8].qty+1
            change = change-500
            Awallet[8].qty = Awallet[8].qty-1
        elif change >= 100 and Awallet[7].qty > 0:
            bn_cn[7].qty = bn_cn[7].qty+1
            change = change-100
            Awallet[7].qty = Awallet[7].qty-1
        elif change >= 50 and Awallet[6].qty > 0:
            bn_cn[6].qty = bn_cn[6].qty+1
            change = change-50
            Awallet[6].qty = Awallet[6].qty-1
        elif change >= 20 and Awallet[5].qty > 0:
            bn_cn[5].qty = bn_cn[5].qty+1
            change = change-20
            Awallet[5].qty = Awallet[5].qty-1
        elif change >= 10 and Awallet[4].qty > 0:
            bn_cn[4].qty = bn_cn[4].qty+1
            change = change-10
            Awallet[4].qty = Awallet[4].qty-1
        elif change >= 5 and Awallet[3].qty > 0:
            bn_cn[3].qty = bn_cn[3].qty+1
            change = change-5
            Awallet[3].qty = Awallet[3].qty-1
        elif change >= 2 and Awallet[2].qty > 0:
            bn_cn[2].qty = bn_cn[2].qty+1
            change = change-2
            Awallet[2].qty = Awallet[2].qty-1
        elif change >= 1 and Awallet[1].qty > 0:
            bn_cn[1].qty = bn_cn[1].qty+1
            change = change-1
            Awallet[1].qty = Awallet[1].qty-1
    
    return bn_cn,Awallet

def MemToFout(Awallet):
    """ Write people Memory to OutPut file """
    fout = open('Wallet.txt', 'w')
    AwMem = len(Awallet)
    with fout:
        for i in range (AwMem):
            fout.write(f'{Awallet[i]}\n')
    fout.close()   
    return

def subchange_addcashWmem(wMem,cashMem):
    for i in range(1,10):
        wMem[i].qty = wMem[i].qty + cashMem[i].qty
        
if __name__ == '__main__':
    wMem = FMC.walletToMem()
    gMem = FMC.goodsToMem()
    gbuy = FMC.buyGoodsItem(9,gMem)           
    ch, cashIn ,change = getCashInMenu(gbuy,gMem)
    subchange_addcashWmem(wMem,cashIn)
    totalMoney = showAllValueMoney(cashIn)
    for i in range (1,10):
        print(wMem[i])
    # print(f'\n\nChoose is [{ch}]')
    # print(f'TotalMoney is {totalMoney}')
    # print(change)