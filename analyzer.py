# ==== DNA SEQUENCE ANALYZER ====
# DATA : NCBI NM_000207 (human insulin mRNA)
# -- Sequencce --

DNA = '''
AGCCCTCCAGGACAGGCTGCATCAGAAGAGGCCATCAAGCAGATCACTGTCCTTCTGCCATGGCCCTGTG
GATGCGCCTCCTGCCCCTGCTGGCGCTGCTGGCCCTCTGGGGACCTGACCCAGCCGCAGCCTTTGTGAAC
CAACACCTGTGCGGCTCACACCTGGTGGAAGCTCTCTACCTAGTGTGCGGGGAACGAGGCTTCTTCTACA
CACCCAAGACCCGCCGGGAGGCAGAGGACCTGCAGGTGGGGCAGGTGGAGCTGGGCGGGGGCCCTGGTGC
AGGCAGCCTGCAGCCCTTGGCCCTGGAGGGGTCCCTGCAGAAGCGTGGCATTGTGGAACAATGCTGTACC
AGCATCTGCTCCCTCTACCAGCTGGAGAACTACTGCAACTAGACGCAGCCCGCAGGCAGCCCCACACCCG
CCGCCTCCTGCACCGAGAGAGATGGAATAAAGCCCTTGAACCAGC
'''
DNA = DNA.replace("\n" , "").replace(" " , "")

#--- Banner and length --

name = ' DNA SEQUENCE ANALYZER '
line = '='*5 + ' ' + name + ' ' + '='*5
print(line)


length = len(DNA)
print(f' Total length of DNA : {length}')

#----validation---
A_count = 0
C_count = 0
G_count = 0
T_count = 0

for base in DNA:
    if base == 'A':
        A_count += +1
    elif base == 'C':
          C_count += +1
    elif base == 'G':
          G_count += +1
    elif base == 'T':
          T_count += +1

print('\nBase Counts')
print(f' A : {A_count}')
print(f' C : {C_count}')
print(f' G : {G_count}')
print(f' T : {T_count}')

#---GC Content--

GC_content = round((G_count + C_count)/length*100,1)
print(GC_content)

if GC_content > 60:
    print("verdict : High GC")
elif GC_content < 40:
      print("verdict : Low GC")
else:
    print("verdict : Moderate GC")

comp = ''
for base in DNA:
    if base == 'A':
        comp += 'T'
    elif base == 'C':
          comp += 'G'
    elif base == 'G':
          comp += 'C'
    elif base == 'T':
          comp += 'A'
print(comp)

rev = ''
for base in DNA:
    rev = base + rev
print(rev)

rev_comp = ''
for base in DNA:
    if base == 'A':
        rev_comp = 'T' + rev_comp
    elif base == 'C':
          rev_comp = 'G' + rev_comp
    elif base == 'G':
          rev_comp = 'C' + rev_comp
    elif base == 'T':
          rev_comp = 'A' + rev_comp
print(rev_comp)

print(len(rev_comp) , rev_comp.count('A'), rev_comp.count('C') , rev_comp.count('G') ,rev_comp.count('T'))

RNA = ''
for base in DNA:
    if base == 'T':
        RNA += 'U'
    else:
        RNA += base
print(RNA)

Valid = True
for i in range(len(DNA)):
    base = DNA[i]
    if base !='A' and base !='C' and base !='G' and base != 'T':
        print(f'INVALID LETTER {base} at position {i}')
        Valid = False
        break

if Valid:
    print('Sequence is Valid')
else:
    print('INVALID sequencing , stopping')
exit()


for i in range(len(DNA)-2):
    if DNA[i:i+3] == 'ATG':
        print(f'Start Codon found at position {i}')
        break


