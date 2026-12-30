# Camera lens, 8 elements, 11.5 mm, f/2.7 to 4.7

- lens: US12704700B2/table-5
- source: US12704700B2
- example: Table 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.5 to 27.5
- f_number: 2.7 to 4.7
- half_field_deg: 14.0 to 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Lens assembly and electronic device
including the same". It has 8 elements and 12 aspheric surfaces. The focal length is 11.5 to 27.5 mm
at f/2.7 to 4.7, with a half field of 14.0 to 5.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 11.5 | 2.7 | 14.0 | 8.77 | 3.48 | 2.87 |
| 2 | 27.5 | 4.7 | 5.8 | 1.21 | 2.08 | 11.83 |
The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.5 | 1.717 / 29.5 |  |
| 2 | infinity | 1.8 | air |  |
| 3 | 21.865 | 1.06 | 1.673 / 32.17 | element 1 |
| 4 | 861.94 | 0.03 | air |  |
| 5 | 8.834 | 1.34 | 1.535 / 55.75 | element 2, asphere |
| 6 | 8.723 | 0.67 | air | asphere |
| 7 | 9.842 | 0.82 | 1.535 / 55.75 | element 3, asphere |
| 8 | 3.485 | d8 | air | asphere |
| 9 | infinity | -0.1 | air | stop |
| 10 | 4.494 | 1.77 | 1.535 / 55.75 | element 4, asphere |
| 11 | -10.555 | 0.47 | air | asphere |
| 12 | -27.731 | 0.6 | 1.762 / 26.61 | element 5 |
| 13 | 7.013 | 0.2 | air |  |
| 14 | 7.932 | 1.66 | 1.535 / 55.75 | element 6, asphere |
| 15 | -15.59 | d15 | air | asphere |
| 16 | -6.972 | 2 | 1.65101 / 21.49 | element 7, asphere |
| 17 | -4.637 | 0.12 | air | asphere |
| 18 | -7.692 | 1.35 | 1.535 / 55.75 | element 8, asphere |
| 19 | 10.545 | d19 | air | asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.431898 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 1.5147 | 5.9033E-04 | -1.4898E-04 | 1.3786E-05 | -4.0575E-07 | 0 |
| 6 | 1.6279 | 1.4782E-03 | -5.3496E-04 | 5.5266E-05 | 1.6653E-07 | 0 |
| 7 | 6.8331 | -1.2404E-02 | 5.5014E-04 | 3.3246E-05 | -2.7146E-06 | 0 |
| 8 | -0.0511 | -1.7369E-02 | 1.3593E-03 | -7.0714E-05 | -6.3344E-07 | 0 |
| 10 | 0.151 | -1.0361E-04 | 2.716E-05 | -2.027E-06 | -2.0701E-07 | 0 |
| 11 | -4.7208 | 3.8281E-03 | -2.7497E-04 | 5.8583E-06 | 0 | 0 |
| 14 | -2.2129 | 5.2906E-03 | -3.5823E-04 | 1.0711E-05 | 0 | 0 |
| 15 | 23.3303 | 3.9729E-03 | 2.2303E-04 | -4.5648E-06 | 2.3406E-06 | 0 |
| 16 | -15.57 | 1.481E-03 | 3.1868E-04 | -1.0832E-05 | 0 | 0 |
| 17 | -0.4951 | 2.1002E-03 | 1.0467E-03 | -2.8037E-04 | 3.2895E-05 | 0 |
| 18 | 6.0634 | -1.8384E-02 | 3.5529E-03 | -6.1768E-04 | 6.3764E-05 | 0 |
| 19 | -10.4142 | -1.5621E-02 | 2.6914E-03 | -3.9677E-04 | 3.9379E-05 | -1.5602E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.5 | mm | 0.06 | printed | Table 7, in text.md |
| f_2 | focal length | position 2 | 27.5 | mm | 0.14 | printed | Table 7, in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 8, 15, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
