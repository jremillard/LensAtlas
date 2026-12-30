# Miniature camera lens, 4 elements, 2.25 mm, f/2.4

- lens: US10222584B2/table-1
- source: US10222584B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.25
- f_number: 2.4
- half_field_deg: 37.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera lens". It has 4
elements and 8 aspheric surfaces. The focal length is 2.25 mm at f/2.4, with a half field of 37.25
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.20321 | 0.34 | 1.5441 / 56.10 | element 1, asphere |
| 2 | 14.22956 | 0.01 | air | asphere |
| 3 | infinity | 0.422 | air | stop |
| 4 | -1.15624 | 0.272 | 1.6398 / 23.27 | element 2, asphere |
| 5 | -2.50000 | 0 | air | asphere |
| 6 | -2.50000 | 0.569 | 1.5441 / 56.10 | element 3, asphere |
| 7 | -0.88285 | 0.35 | air | asphere |
| 8 | 0.75319 | 0.219 | 1.5441 / 56.10 | element 4, asphere |
| 9 | 0.53220 | 0.402 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 56.17 | filter or cover glass |
| 11 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.34877 | 1.6459E+00 | -1.0747E+01 | 6.3811E+01 | -2.8651E+02 | 8.3383E+02 | -1.4124E+03 | 1.0293E+03 |
| 2 | 73.2023 | -5.702E-02 | -4.3241E+00 | 8.0472E+01 | -8.8125E+02 | 5.2281E+03 | -1.6082E+04 | 2.0051E+04 |
| 4 | 1.502403 | -3.0865E-01 | 2.1703E+00 | -2.8776E+01 | 2.0077E+02 | -7.5143E+02 | 1.4302E+03 | -1.0655E+03 |
| 5 | -21.22605 | -7.1265E-01 | 3.1537E+00 | -4.0139E+00 | -9.5999E+00 | 4.8304E+01 | -7.6003E+01 | 4.4479E+01 |
| 6 | -21.22605 | -7.1265E-01 | 3.1537E+00 | -4.0139E+00 | -9.5999E+00 | 4.8304E+01 | -7.6003E+01 | 4.4479E+01 |
| 7 | -0.1907316 | 4.2935E-02 | 1.3224E-01 | 2.1599E-02 | 6.3774E-02 | 1.3933E-01 | 1.9106E-01 | 0 |
| 8 | -2.963059 | -5.4742E-01 | 1.7895E-01 | 4.6983E-01 | -6.6192E-01 | 3.9005E-01 | -1.1273E-01 | 1.3E-02 |
| 9 | -2.034427 | -6.9351E-01 | 8.1222E-01 | -6.6272E-01 | 3.8305E-01 | -1.5078E-01 | 3.5568E-02 | -3.7158E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.25 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
