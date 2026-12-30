# Zoom lens, 16 elements, 10.29 to 23.39 mm, f/3.6 to 4.6

- lens: US8169718B2/embodiment-3
- source: US8169718B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.29 to 23.39
- f_number: 3.6 to 4.6
- half_field_deg: 55.69 to 31.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Wide-angle zoom lens". It has 16 elements and 4
aspheric surfaces. The focal length is 10.29 to 23.39 mm at f/3.6 to 4.6, with a half field of 55.69
to 31.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 10.29 | 3.6 | 55.69 | 22.252 | 1 | 10.6954 | 38.918311 |
| 2 | 15.6 | 4.15 | 42.7 | 11.5339 | 7.8478 | 5.7013 | 45.798881 |
| 3 | 23.39 | 4.6 | 31.315 | 4.8871 | 14.5915 | 0.8 | 57.954211 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.2892 | 3 | 1.7433 / 49.22 | element 1, asphere |
| 2 | 13.3 | 17.1746 | air | asphere |
| 3 | -550.1946 | 1.1 | 1.83481 / 42.72 | element 2 |
| 4 | 26.8414 | 0.25 | 1.5146 / 49.96 | element 3 |
| 5 | 31.7796 | 0.838 | air | asphere |
| 6 | 19.6685 | 4.8948 | 1.69895 / 30.05 | element 4 |
| 7 | 43.3886 | d7 | air |  |
| 8 | infinity | 1.6759 | air | stop |
| 9 | -70.7449 | 2.4534 | 1.68893 / 31.16 | element 5 |
| 10 | -14.1775 | 0.8 | 1.883 / 40.8 | element 6 |
| 11 | -37.9248 | 0.15 | air |  |
| 12 | 33.1085 | 3.7574 | 1.58913 / 61.25 | element 7 |
| 13 | -14.2673 | 0.7937 | 1.8061 / 33.27 | element 8 |
| 14 | -28.7457 | d14 | air |  |
| 15 | -29.9856 | 0.8 | 1.8042 / 46.5 | element 9 |
| 16 | 23.8293 | 2.5887 | 1.92286 / 20.88 | element 10 |
| 17 | 241.4124 | d17 | air |  |
| 18 | 40.5319 | 4.7504 | 1.497 / 81.61 | element 11 |
| 19 | -35.4136 | 0.15 | air |  |
| 20 | 49.8255 | 0.9 | 1.90366 / 31.31 | element 12 |
| 21 | 17.3 | 11.4746 | 1.497 / 81.61 | element 13 |
| 22 | -14.5 | 0.9 | 1.90366 / 31.31 | element 14 |
| 23 | -20.5448 | 0.2 | air |  |
| 24 | -34.3632 | 0.2 | 1.5146 / 49.96 | element 15, asphere |
| 25 | -31.0708 | 1.3 | 1.834 / 37.34 | element 16 |
| 26 | -37.8865 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -23.358778 | 1.38306E-05 | -2.84728E-08 | 4.73046E-11 | -4.18342E-14 | 1.5734E-17 |
| 2 | -0.865462 | 6.17175E-07 | 6.24054E-08 | -1.843E-10 | 3.28276E-13 | 7.73908E-16 |
| 5 | 1.536049 | 2.93177E-05 | -1.26814E-07 | 8.44851E-10 | -3.24948E-12 | 6.3429E-15 |
| 24 | -0.133768 | -1.02523E-05 | 1.05589E-08 | 2.25709E-11 | 1.59981E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.29 | mm | 0.0412 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 15.6 | mm | 0.0624 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 23.39 | mm | 0.0936 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
