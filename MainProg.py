import MenuFn as MFn
import FileAndMEM_class as FMC
#import os
#import msvcrt
if __name__ == '__main__':
    iMain = MFn.getMainMenu()
    while iMain == 's':
            print(" ")
            print("Enter your password : ") 
            password = MFn.getPWD(4)
            if(password == '1597') :
                print(f'\nPassword is correct')
                break
            else :
                iMain = MFn.getMainMenu()    

    while (iMain != 's'):
        if iMain == 'b':
            wMem = FMC.walletToMem()
            gMem = FMC.goodsToMem()          
            iBuy = MFn.getBuyGoodsMenu(gMem)
            while (iBuy != 'e'):
                if (iBuy != 'e'):
                    gbuy = FMC.buyGoodsItem(int(iBuy),gMem)
                    ch, cashIn ,change,gMem = MFn.getCashInMenu(gbuy,gMem)
                    FMC.MemToGoods(gMem)
                    MFn.subchange_addcashWmem(wMem,cashIn)
                    totalMoney = MFn.showAllValueMoney(cashIn)
                    print(f'\n\nChoose is [{ch}]')
                    print(f'TotalMoney is {totalMoney}')
                    if ch != 'c' :
                        cgmem,newWem = MFn.Change_money(wMem,change)
                        changeMenu = MFn.ChangeMenu(cgmem,change,gbuy)
                        MFn.MemToFout(newWem)
                    else :
                        print(f'----------Cancel Purchase---------')
                        for i in range (len(cashIn)):
                            if cashIn[i].qty:
                                print(cashIn[i])
                                                          
                    MFn.raw_input(2,f'\nBuy Goods Menu Select {iBuy}\nPress Any key ')
                else:
                    MFn.raw_input(2,'\nEnd Buys Menu\nPress Any key ')  
                iBuy = MFn.getBuyGoodsMenu(gMem)   
            iMain = MFn.getMainMenu()

        elif iMain == 'm':
            print(" ")
            print("Enter your password : ") 
            password = MFn.getPWD(4)
            if(password == '3688') :
                print(f'\nPassword is correct')
                iMainten = MFn.mainTenanceMenu()
                while iMainten != 't': 
                    if iMainten =='p':
                        gMem = FMC.goodsToMem()  
                        g = FMC.inputAllGoodsMemQty(gMem)
                        FMC.MemToGoods(g)
                        iMainten = MFn.mainTenanceMenu()
                    if iMainten =='b':
                        wMem = FMC.walletToMem()
                        w = FMC.inputAllWalletMemQty(wMem)
                        FMC.MemToWallet(w)
                        iMainten = MFn.mainTenanceMenu()
                    if iMainten == 't':
                        pass
                iMain = MFn.getMainMenu()     

        while iMain == 's':
            print(" ")
            print("Enter your password : ") 
            password = MFn.getPWD(4)
            if(password == '1597') :
                print(f'\nPassword is correct')
                break
            else :
                iMain = MFn.getMainMenu()

    MFn.raw_input(1,'\nShutdown \nPress Any Key ')