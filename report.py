import csv
def reporter():
    c = 0
    peredal, otvet, neotvet = 0,0,0
    jaloba,vopros,oshibka,zayavka, ne_po_teme =0,0,0,0,0
    with open("log.csv", mode="r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")
        next(reader)
        l = list(reader)
        for i in range(len(l)):
            if l[i][5] == "передал человеку":
                peredal+=1
            if l[i][5] == "ответил":
                otvet+=1
            if l[i][5] == 'отказал':
                neotvet+=1
            if l[i][4] == 'жалоба':
                jaloba+=1
            if l[i][4] == 'ошибка':
                oshibka+=1
            if l[i][4] == 'не по теме':
                ne_po_teme+=1
            if l[i][4] == 'вопрос':
                vopros+=1
            if l[i][4] == 'заявка':
                zayavka+=1
        stat = [peredal // 2, otvet // 2, neotvet // 2, jaloba // 2, vopros // 2,  zayavka // 2, ne_po_teme // 2, oshibka // 2,]
        return stat
