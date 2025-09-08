default rel

section .data
    i3fmt db "%d %d %d",0
    i2fmt db "%d %d",0
    i1fmt db "%d",0

section .text
    global main
    extern printf
    extern scanf
    extern puts
    extern getchar
    extern qmul
    extern qswap
    

;아니 그리고 데이터가 왜 텍스트보다 위에 올라가지?
;그리고 문자열은 코드로 올라가는거 아니었나?

main:
    push rbp
    mov rbp, rsp
    sub rsp, 64          ; 스택 16바이트 정렬 보정? 이건 뭐지

    ; lea rbx, [hello]
    ; mov byte [rbx+1],0x64;왜 +로 접근하지?





loop_start2:


loop_end2:


    xor rax,rax
    add rsp, 64
    pop rbp
    ret