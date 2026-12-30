# Miniature camera lens, 7 elements, 7.5 mm

- lens: US11747594B2/embodiment-7
- source: US11747594B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: not given
- half_field_deg: 24.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.5 mm, with a half
field of 24.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6392 | air | 0 in the patent, stop |
| 2 | 1.6461 | 0.9121 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 919.8064 | 0.0735 | air | 2 in the patent, asphere |
| 4 | 36.4582 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.9484 | 0.3588 | air | 4 in the patent, asphere |
| 6 | 5.8982 | 0.2545 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | -24.5543 | 0.1372 | air | 6 in the patent, asphere |
| 8 | -4.0634 | 0.2 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 16.8038 | 0.3587 | air | 8 in the patent, asphere |
| 10 | -22.7172 | 0.2 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 57.6118 | 0.9724 | air | 10 in the patent, asphere |
| 12 | -6.1741 | 0.3629 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -4.3209 | 0.811 | air | 12 in the patent, asphere |
| 14 | -1.9712 | 0.509 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -4.586 | 0.4399 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.0404 | -8.7604E-04 | -1.9E-03 | 6.416E-05 | -1.1324E-05 | -9.8222E-04 |
| 3 | -30 | -8.0133E-03 | 1.8929E-03 | 1.414E-03 | -3.1357E-05 | -2.6385E-04 |
| 4 | 25 | 1.547E-02 | 8.4085E-03 | 6.3782E-03 | 3.7662E-03 | -1.4588E-03 |
| 5 | 6.1167 | 3.5642E-03 | 1.2206E-02 | 9.3122E-03 | 5.2251E-03 | 8.6819E-03 |
| 6 | -21.4892 | -3.3078E-02 | -4.557E-03 | 1.2006E-02 | 4.9977E-03 | -6.4339E-03 |
| 7 | -30 | 2.2222E-02 | 1.8308E-02 | 1.7022E-03 | -7.3911E-03 | -2.0316E-02 |
| 8 | -14.347 | 8.1376E-02 | 9.6114E-03 | 1.948E-03 | -4.0087E-03 | -5.4033E-03 |
| 9 | -30 | -3.1814E-02 | -1.2474E-02 | -6.41E-03 | 2.153E-03 | 7.3537E-03 |
| 10 | 25 | -1.1615E-01 | -2.4073E-02 | -1.5757E-02 | -5.1996E-03 | -9.0416E-03 |
| 11 | -30 | -5.8935E-03 | -2.559E-03 | 7.472E-04 | 5.246E-04 | -3.1808E-06 |
| 12 | -16.6693 | 2.5192E-02 | -4.471E-03 | -2.14E-04 | 1.5361E-04 | -2.6984E-05 |
| 13 | -1.6695 | 3.9161E-02 | -9.192E-03 | 9.866E-04 | -1.3976E-05 | -1.1882E-05 |
| 14 | -4.8092 | 5.5931E-03 | -1.679E-03 | 4.355E-04 | -2.8666E-05 | -1.1076E-06 |
| 15 | 1.6625 | 8.6814E-03 | -3.038E-03 | 3.408E-04 | 1.7498E-06 | -8.3533E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.13 | printed | lens table of Embodiment 7 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | lens table of Embodiment 7 in text.md |
| f_element6 | focal length of element 6 in air |  | 20.94 | mm | 0.168 | printed | lens table of Embodiment 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.83 | mm | 0.0386 | printed | lens table of Embodiment 7 in text.md |
| f_element7 | focal length of element 7 in air |  | -6.91 | mm | 0.0553 | printed | lens table of Embodiment 7 in text.md |
| f_element3 | focal length of element 3 in air |  | 7.47 | mm | 0.0598 | printed | lens table of Embodiment 7 in text.md |
| f_element4 | focal length of element 4 in air |  | -5.97 | mm | 0.0478 | printed | lens table of Embodiment 7 in text.md |
| f_element5 | focal length of element 5 in air |  | -29.82 | mm | 0.239 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 7.406 mm and the patent prints 7.5. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
