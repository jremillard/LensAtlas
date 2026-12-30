# Miniature camera lens, 3 elements, 2.14 mm, f/2

- lens: US9304302B2/table-5
- source: US9304302B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 3
elements and 6 aspheric surfaces. The focal length is 2.14 mm at f/2, with a half field of 57
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.100 | 1 | 1.492 / 57.8 | element 1, asphere |
| 2 | 1.405 | 1.93 | air | asphere |
| 3 | 5.600 | 1.83 | 1.583 / 30.2 | element 2, asphere |
| 4 | -34.000 | 1.454 | air | asphere |
| 5 | infinity | 0.141 | air | stop |
| 6 | 3.900 | 1.5 | 1.532 / 55.7 | element 3, asphere |
| 7 | -3.040 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.76 | air |  |
| 10 | infinity | 1.22 | 1.544 / 70.1 | filter or cover glass |
| 11 | infinity | 0.18 | air |  |
| 12 | infinity | 0.75 | 1.517 / 64.2 | filter or cover glass |
| 13 | infinity | 1.195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.1E-03 | 1.83E-05 | 4.38E-07 |
| 2 | -0.835 | 1.2E-02 | 5.3E-04 | -2.14E-04 |
| 3 | 0 | -6.41E-03 | -1.08E-03 | -1.34E-04 |
| 4 | 0 | -5.64E-03 | -7.5E-04 | 3.32E-04 |
| 6 | 0 | -3.15E-03 | 1.1E-03 | 4.68E-04 |
| 7 | -2.8 | 3.36E-03 | 8.61E-04 | 5.56E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
