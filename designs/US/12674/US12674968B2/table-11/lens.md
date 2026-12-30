# Camera lens, 8 elements, 11.4 to 26.5 mm, f/2.5 to 4.4

- lens: US12674968B2/table-11
- source: US12674968B2
- example: Table 11, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.4 to 26.5
- f_number: 2.5 to 4.4
- half_field_deg: 14 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Lens assembly and electronic device
including the same". It has 8 elements and 10 aspheric surfaces. The focal length is 11.4 to 26.5 mm
at f/2.5 to 4.4, with a half field of 14 to 6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 11.4 | 2.5 | 14 | 8.44 | 3.33 | 3.03 | 0.344873 |
| 2 | 26.5 | 4.4 | 6 | 0.8 | 2.04 | 11.96 | 0.331223 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.717 / 29.5 |  |
| 2 | infinity | 1.8 | air |  |
| 3 | -15.632 | 0.65 | 1.544 / 56.09 | element 1, asphere |
| 4 | 12.7 | 0.17 | air | asphere |
| 5 | 13.248 | 0.87 | 1.847 / 23.78 | element 2 |
| 6 | 23.577 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 7.104 | 1.42 | 1.497 / 81.61 | element 3 |
| 9 | 39.407 | 0.1 | air |  |
| 10 | 9.641 | 2.01 | 1.544 / 56.09 | element 4, asphere |
| 11 | -46.251 | 1.62 | air | asphere |
| 12 | -115.599 | 0.7 | 1.805 / 25.46 | element 5 |
| 13 | 6.678 | 0.27 | air |  |
| 14 | 7.082 | 2 | 1.535 / 55.71 | element 6, asphere |
| 15 | -12.652 | d15 | air | asphere |
| 16 | -13.883 | 2 | 1.65038 / 21.52 | element 7, asphere |
| 17 | -5.88 | 0.49 | air | asphere |
| 18 | -4.174 | 0.64 | 1.535 / 55.71 | element 8, asphere |
| 19 | 55.86 | d19 | air | asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 2.0149 | -8.4871E-05 | 1.2499E-05 | -3.1977E-07 | 0 | 0 | 0 |
| 4 | -1.0807 | -1.0826E-04 | 1.2448E-05 | -3.3945E-07 | 0 | 0 | 0 |
| 10 | 0 | -4.4337E-04 | -1.0161E-05 | -2.3551E-07 | 0 | 0 | 0 |
| 11 | -72.3056 | -1.463E-04 | -5.6593E-06 | 0 | 0 | 0 | 0 |
| 14 | -0.9839 | 0 | -1.0066E-05 | 6.015E-06 | 0 | 0 | 0 |
| 15 | 1.5561 | 6.1265E-04 | -1.5019E-05 | 6.8345E-06 | 0 | 0 | 0 |
| 16 | -15.53 | 2.5008E-03 | -8.9173E-05 | 2.6688E-06 | 1.2304E-06 | 0 | 0 |
| 17 | -11.3717 | -3.7816E-04 | -5.5924E-04 | 4.5411E-05 | 4.8107E-06 | 0 | 0 |
| 18 | -15 | -2.2033E-02 | 3.2619E-03 | -7.0389E-04 | 1.3539E-04 | -9.543E-06 | 0 |
| 19 | 3.7659 | -3.5112E-03 | -2.06E-03 | 1.2027E-03 | -3.0344E-04 | 4.1487E-05 | -2.3612E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.4 | mm | 0.0456 | printed | lens table of Table 11 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the field of view as a full angle: 28.0 to 12.0 degrees. As half angles the rays
  would not fit the printed effective radii.
