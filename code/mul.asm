default rel

section .text
    global qmul
    
;rax : 반환값
;rbx : 임시 저장
;rcx : 인자1
;rdx : 인자2
qmul:
    push rbp
    mov rbp,rsp
    xor rax,rax
loop_start:

    test rdx,1
    jz loop_not_add
    add rax, rcx
loop_not_add:
    shl rcx,1
    shr rdx,1
    cmp rdx, 0
    jne loop_start
    pop rbp
    ret