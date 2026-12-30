# Zoom lens, 9 elements, 20.62 to 48.53 mm, f/3.56 to 5.85

- lens: US8462444B2/table-4
- source: US8462444B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 20.62 to 48.53
- f_number: 3.56 to 5.85
- half_field_deg: 37.05 to 16.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 9 elements
and 1 aspheric surface. The focal length is 20.62 to 48.53 mm at f/3.56 to 5.85, with a half field
of 37.05 to 16.25 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.62 | 3.56 | 37.05 | infinity | 17.539 | 3.738 | 4.486 | 18.952 |
| 2 | 31.63 | 4.45 | 24.5 | infinity | 7.58 | 4.968 | 3.256 | 27.625 |
| 3 | 48.53 | 5.85 | 16.25 | infinity | 1.303 | 6.574 | 1.65 | 40.51 |
| 4 | not given | not given | not given | 190 | 20.49 | 3.738 | 4.486 | 18.952 |
| 5 | not given | not given | not given | 190 | 10.531 | 4.968 | 3.256 | 27.625 |
| 6 | not given | not given | not given | 190 | 4.254 | 6.574 | 1.65 | 40.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.07600 | 1.2 | 1.74330 / 49.22 | element 1 |
| 2 | 13.26300 | 5.93 | air |  |
| 3 | -52.60600 | 1.2 | 1.65844 / 50.85 | element 2 |
| 4 | 106.37500 | 0.2 | air |  |
| 5 | 28.45500 | 2.37 | 1.92286 / 20.88 | element 3 |
| 6 | 64.85500 | d6 | air |  |
| 7 | 21.21700 | 2.99 | 1.48749 / 70.44 | element 4 |
| 8 | -35.55500 | 0.67 | air |  |
| 9 | infinity | 0.51 | air | stop |
| 10 | 15.96400 | 3.72 | 1.63854 / 55.45 | element 5 |
| 11 | -113.11500 | 0.8 | 1.84666 / 23.78 | element 6 |
| 12 | 26.44900 | d12 | air |  |
| 13 | -24.29500 | 1.5 | 1.49700 / 81.61 | element 7 |
| 14 | 114.96600 | d14 | air |  |
| 15 | 27.87000 | 3.5 | 1.51424 / 63.88 | element 8 |
| 16 | -26.66100 | 2.27 | air | asphere |
| 17 | -24.78100 | 1.1 | 1.51680 / 64.20 | element 9 |
| 18 | -183.00000 | d18 | air |  |
| 19 | infinity | 2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 9.83826E-05 | 1.99127E-07 | 1.60199E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.62 | mm | 0.0825 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0103 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 31.63 | mm | 0.127 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0158 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.53 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0243 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial image distance from the last surface | position 4, object at 190 mm | 1 | mm | 0.00933 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial image distance from the last surface | position 5, object at 190 mm | 1 | mm | 0.0136 | printed | TABLE-US-00004 or the text next to it |
| bf_6 | paraxial image distance from the last surface | position 6, object at 190 mm | 1 | mm | 0.0192 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20.
- The printed angle is the full field; half of it is given here.
- The settings for a near object are printed too: focal length, F-number and field are not printed
  for them.
- The row of the stop (STO) of the patent is surface 9 here.
