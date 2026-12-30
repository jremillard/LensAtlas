# Miniature camera lens, 4 elements, 2.77 mm, f/1.99

- lens: US11112589B2/table-10
- source: US11112589B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.77
- f_number: 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.77 mm at f/1.99.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- F-number 1.99 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.27.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5365 | 0.4144 | 1.53 / 55.8 | element 1, asphere |
| 2 | 6.0104 | 0.0372 | air | asphere |
| 3 | infinity | 0.4867 | air | stop |
| 4 | -10.4000 | 0.235 | 1.53 / 55.8 | element 2, asphere |
| 5 | -16.5645 | 0.3721 | air | asphere |
| 6 | -0.7320 | 0.4002 | 1.62 / 23.5 | element 3, asphere |
| 7 | -0.6956 | 0.035 | air | asphere |
| 8 | 1.3837 | 0.5707 | 1.62 / 23.5 | element 4, asphere |
| 9 | 0.9933 | 0.4959 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.7108 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.7179 | 9.4183E-04 | -3.5073E-02 | 5.2869E-01 | -3.8901E+00 | 1.0735E+01 | -1.4059E+01 | 6.8164E+00 |
| 2 | 39.8476 | -2.7337E-02 | -1.2398E+00 | 9.9925E+00 | -4.8582E+01 | 1.2862E+02 | -1.7718E+02 | 9.8971E+01 |
| 4 | 76.2814 | -3.0312E-01 | 3.9173E-01 | -7.4034E+00 | 3.7322E+01 | -9.8884E+01 | 1.3136E+02 | -6.7044E+01 |
| 5 | 99 | -1.7138E-01 | 3.4065E-01 | -4.6902E+00 | 1.7696E+01 | -3.5223E+01 | 3.5846E+01 | -1.4146E+01 |
| 6 | -0.6841 | 6.2725E-01 | -1.004E+00 | -8.9468E-02 | 3.0021E+00 | -5.1823E+00 | 5.0135E+00 | -2.2328E+00 |
| 7 | -2.5998 | -2.2743E-01 | -1.3536E-01 | 1.3259E+00 | -4.2857E+00 | 6.6259E+00 | -4.6342E+00 | 1.1988E+00 |
| 8 | -0.7437 | -2.437E-01 | 1.2828E-01 | -4.8259E-02 | 1.2012E-02 | -1.9278E-03 | 1.6214E-04 | -4.4763E-06 |
| 9 | -7.3145 | -4.3387E-02 | 6.3912E-03 | 9.4708E-04 | 1.9733E-04 | -3.3284E-04 | 6.7515E-05 | -4.3916E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0218 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2 the focal length is
  2.754 mm and the rays meet; with the printed ones it is 2.754 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
