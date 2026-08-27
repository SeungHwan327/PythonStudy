katok = ["원이","미나미","제나","메이","리브"]

def insert_data(position, friend):

    if position <0 or position> len(katok) :
        print("데이터를 삽입할 범위를 벗어났습니다.")
        return

    katok.append(None)
    kLen = len(katok)

    for i in range(kLen-1, position, -1) :
        katok[i] = katok[i-1]
        katok[i-1] = None

    katok[position] = friend

insert_data(2,'스타벅스')
print(katok)
insert_data(6,'메가커피')
print(katok)
