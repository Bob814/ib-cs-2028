def show_file(filename: str):
    f = open(filename, "rt")  # Read, Write, Append
    # with open(filename) as f:
    while True:
        line = f.read()
        if line == '':
            break

        print(f"LINE: {line}", end='')

        # for line in f:
        #     # DO something with the line
        #     pass


show_file("/Users/jonan/LABS/Edu & Medium/DP CS/class/class.txt")

# Simple loop for assembler visualization


def simpleton():
    sum = 0
    for i in range(10):
        sum += i

    """
    x86 (18 bytes)"

    ; Address   Machine code      Assembly          Comment

    0000      B8 00 00 00 00    MOV EAX, 0        ; sum = 0
    0005      B9 00 00 00 00    MOV ECX, 0        ; i = 0
    000A      01 C8             ADD EAX, ECX      ; sum += i
    000C      41                INC ECX           ; i += 1
    000D      83 F9 0A          CMP ECX, 10       ; compare i with 10
    0010      7C F8             JL  000A          ; jump back if i < 10

    ARM: (24 bytes)
    ; Address   Machine code   Assembly          Comment

    0000      E3A00000       MOV R0, #0        ; sum = 0
    0004      E3A01000       MOV R1, #0        ; i = 0
    0008      E0800001       ADD R0, R0, R1    ; sum += i
    000C      E2811001       ADD R1, R1, #1    ; i += 1
    0010      E351000A       CMP R1, #10       ; compare i with 10
    0014      BAFFFFFB       BLT 0008          ; jump back if i < 10

    BYTECODE (48 bytes):
    Address  Hex     Binary              Instruction
    ───────────────────────────────────────────────────────────
    00       95 00   10010101 00000000   RESUME         0

    02       53 00   01010011 00000000   LOAD_CONST     0 (0)
    04       72 00   01110010 00000000   STORE_NAME     0 (sum)

    06       5C 01   01011100 00000001   LOAD_NAME      1 (range)
    08       22 00   00100010 00000000   PUSH_NULL
    10       53 01   01010011 00000001   LOAD_CONST     1 (10)
    12       35 01   00110101 00000001   CALL           1
    14       00 00   00000000 00000000   CACHE
    16       00 00   00000000 00000000   CACHE
    18       00 00   00000000 00000000   CACHE
    20       13 00   00010011 00000000   GET_ITER

    22       48 08   01001000 00001000   FOR_ITER       8
    24       00 00   00000000 00000000   CACHE
    26       72 02   01110010 00000010   STORE_NAME     2 (i)
    28       5C 00   01011100 00000000   LOAD_NAME      0 (sum)
    30       5C 02   01011100 00000010   LOAD_NAME      2 (i)
    32       2D 0D   00101101 00001101   BINARY_OP      13 (+=)
    34       00 00   00000000 00000000   CACHE
    36       72 00   01110010 00000000   STORE_NAME     0 (sum)
    38       4D 0A   01001101 00001010   JUMP_BACKWARD  10
    40       00 00   00000000 00000000   CACHE

    42       0B 00   00001011 00000000   END_FOR
    44       20 00   00100000 00000000   POP_TOP
    46       67 02   01100111 00000010   RETURN_CONST  2 (None)

    """
