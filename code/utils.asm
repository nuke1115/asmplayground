default rel

section .text
    global qswap

qswap:
    push rbp
    mov rbp, rsp

    mov eax, dword[rcx]
    mov ebx, dword[rdx]
    mov dword[rcx],ebx
    mov dword[rdx],eax
    

    pop rbp
    ret
