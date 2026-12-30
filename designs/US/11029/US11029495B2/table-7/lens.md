# Miniature camera lens, 5 elements, 5.56 mm

- lens: US11029495B2/table-7
- source: US11029495B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 5.56 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.42.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3849 | 0.8965 | 1.55 / 56.1 | element 1, asphere |
| 2 | -18.2880 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 4.2124 | 0.29 | 1.67 / 20.4 | element 2, asphere |
| 5 | 1.5215 | 0.3637 | air | asphere |
| 6 | -7.9544 | 0.29 | 1.55 / 56.1 | element 3, asphere |
| 7 | 56.7679 | 1.0852 | air | asphere |
| 8 | -3.6307 | 0.6296 | 1.65 / 23.5 | element 4, asphere |
| 9 | -2.0720 | 0.0713 | air | asphere |
| 10 | -2.1220 | 0.33 | 1.54 / 55.8 | element 5, asphere |
| 11 | -200.0000 | 0.2739 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.4087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0862 | 2.729E-03 | -2.3524E-02 | 7.7463E-02 | -1.4223E-01 | 1.2039E-01 | -6.1759E-04 | -8.556E-02 | 6.4124E-02 | -1.5825E-02 |
| 2 | -99 | -9.5928E-02 | 5.1921E-01 | -1.4611E+00 | 2.9001E+00 | -4.0019E+00 | 3.6383E+00 | -2.0282E+00 | 6.0573E-01 | -6.9391E-02 |
| 4 | 12.8084 | -2.6657E-01 | 8.1191E-01 | -1.7266E+00 | 2.4275E+00 | -1.4001E+00 | -2.0052E+00 | 4.845E+00 | -3.9243E+00 | 1.1834E+00 |
| 5 | -0.2632 | -1.9622E-01 | 1.4733E+00 | -1.1164E+01 | 7.7842E+01 | -3.533E+02 | 1.013E+03 | -1.7676E+03 | 1.7142E+03 | -7.0768E+02 |
| 6 | -56.9982 | 1.5881E-01 | -8.9899E-01 | 1.2631E+01 | -9.134E+01 | 4.0625E+02 | -1.1375E+03 | 1.9534E+03 | -1.8806E+03 | 7.7802E+02 |
| 7 | -99 | 1.6386E-01 | 1.0113E+00 | -1.0338E+01 | 6.7525E+01 | -2.7552E+02 | 7.0096E+02 | -1.0814E+03 | 9.248E+02 | -3.3616E+02 |
| 8 | -1.1455 | 8.6654E-02 | -4.0502E-01 | 9.0661E-01 | -1.4108E+00 | 1.3105E+00 | -6.9698E-01 | 1.8156E-01 | -6.9644E-03 | -4.1318E-03 |
| 9 | -1.9226 | 2.6348E-01 | -8.1129E-01 | 1.1841E+00 | -1.1208E+00 | 6.574E-01 | -2.2339E-01 | 3.764E-02 | -1.3217E-03 | -2.6811E-04 |
| 10 | -0.1848 | 3.0139E-02 | -4.337E-01 | 8.6471E-01 | -8.6615E-01 | 5.3891E-01 | -2.1332E-01 | 5.1913E-02 | -7.0607E-03 | 4.1003E-04 |
| 11 | -99 | -3.3601E-01 | 4.3702E-01 | -4.4737E-01 | 3.7817E-01 | -2.2474E-01 | 8.5307E-02 | -1.9601E-02 | 2.4876E-03 | -1.3418E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.0983 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.566 mm
  and the rays meet; with the printed ones it is 5.471 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12.
