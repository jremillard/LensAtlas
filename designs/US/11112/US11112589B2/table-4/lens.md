# Miniature camera lens, 4 elements, 2.68 mm, f/1.65

- lens: US11112589B2/table-4
- source: US11112589B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.68
- f_number: 1.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.68 mm at f/1.65.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 3.
- F-number 1.65 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.27.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4700 | 0.4422 | 1.53 / 55.8 | element 1, asphere |
| 2 | 5.1876 | 0.0758 | air | asphere |
| 3 | infinity | 0.4468 | air | stop |
| 4 | -8.1499 | 0.235 | 1.53 / 55.8 | element 2, asphere |
| 5 | -7.1057 | 0.2155 | air | asphere |
| 6 | -0.8017 | 0.4194 | 1.62 / 23.5 | element 3, asphere |
| 7 | -0.7540 | 0.035 | air | asphere |
| 8 | 1.1245 | 0.3928 | 1.62 / 23.5 | element 4, asphere |
| 9 | 0.8779 | 0.611 | air | asphere |
| 10 | infinity | 0.61 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.4476 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2824 | 7.4569E-03 | -9.5613E-02 | 1.2423E+00 | -5.8623E+00 | 1.2847E+01 | -1.3603E+01 | 5.4441E+00 |
| 2 | 39.7829 | -5.5338E-02 | 2.4126E-02 | -1.6594E+00 | 9.0961E+00 | -2.5489E+01 | 3.4167E+01 | -1.8281E+01 |
| 4 | 91.5601 | -1.4774E-01 | -7.2162E-01 | 1.6565E+00 | -5.4087E+00 | 1.4357E+01 | -2.6295E+01 | 2.0055E+01 |
| 5 | -83.1198 | -2.7785E-02 | -2.1709E-01 | -2.0157E+00 | 8.9262E+00 | -1.7485E+01 | 1.6568E+01 | -5.8516E+00 |
| 6 | -0.846 | 7.2333E-01 | -2.0252E+00 | 3.3328E+00 | -3.9654E+00 | 5.61E+00 | -5.1002E+00 | 1.7628E+00 |
| 7 | -2.7534 | -1.3423E-01 | -9.0526E-01 | 4.0062E+00 | -9.5217E+00 | 1.265E+01 | -8.2701E+00 | 2.0948E+00 |
| 8 | -1.3874 | -4.6097E-01 | 4.6392E-01 | -3.8274E-01 | 2.216E-01 | -8.1453E-02 | 1.6599E-02 | -1.3968E-03 |
| 9 | -5.9267 | -1.0023E-01 | 2.1762E-02 | 1.1125E-02 | -1.7621E-02 | 8.9432E-03 | -2.2004E-03 | 2.1301E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0191 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2 the focal length is
  2.667 mm and the rays meet; with the printed ones it is 2.667 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
