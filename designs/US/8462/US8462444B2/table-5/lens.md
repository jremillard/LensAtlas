# Zoom lens, 9 elements, 20.6 to 48.5 mm, f/3.57 to 5.82

- lens: US8462444B2/table-5
- source: US8462444B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 20.6 to 48.5
- f_number: 3.57 to 5.82
- half_field_deg: 37.1 to 16.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 9 elements
and 1 aspheric surface. The focal length is 20.6 to 48.5 mm at f/3.57 to 5.82, with a half field of
37.1 to 16.25 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 3.57 | 37.1 | infinity | 21.471 | 2.745 | 7.153 | 20.834 |
| 2 | 34 | 4.62 | 22.9 | infinity | 7.605 | 4.607 | 5.291 | 30.759 |
| 3 | 48.5 | 5.82 | 16.25 | infinity | 1.5 | 6.604 | 3.293 | 40.73 |
| 4 | not given | not given | not given | 200 | 24.827 | 2.745 | 7.153 | 20.834 |
| 5 | not given | not given | not given | 200 | 10.962 | 4.607 | 5.291 | 30.759 |
| 6 | not given | not given | not given | 200 | 4.856 | 6.604 | 3.293 | 40.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.81500 | 1.22 | 1.74330 / 49.2 | element 1 |
| 2 | 14.07100 | 6.33 | air |  |
| 3 | -59.57400 | 1.1 | 1.56883 / 56.0 | element 2 |
| 4 | 59.57400 | 0.1 | air |  |
| 5 | 26.66500 | 2.1 | 1.92286 / 20.9 | element 3 |
| 6 | 51.01600 | d6 | air |  |
| 7 | 22.77200 | 2.35 | 1.48749 / 70.4 | element 4 |
| 8 | -35.81300 | 0.91 | air |  |
| 9 | 19.83600 | 3 | 1.70154 / 41.1 | element 5 |
| 10 | -31.52900 | 0.65 | 1.84666 / 23.8 | element 6 |
| 11 | 41.10100 | 2.1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -36.80100 | 0.9 | 1.49700 / 81.6 | element 7 |
| 14 | 36.80100 | d14 | air |  |
| 15 | 50.38200 | 2.8 | 1.58913 / 61.1 | element 8 |
| 16 | -20.28900 | 1.16 | air | asphere |
| 17 | -15.49500 | 1.4 | 1.58144 / 40.9 | element 9 |
| 18 | -32.67800 | d18 | air |  |
| 19 | infinity | 2 | 1.51680 / 64.2 | prism, filter or cover glass |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 3.2 | 8.325631E-05 | 2.758356E-07 | 6.011031E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0377 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.049 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0545 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial image distance from the last surface | position 4, object at 200 mm | 1 | mm | 0.04 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial image distance from the last surface | position 5, object at 200 mm | 1 | mm | 0.0538 | printed | TABLE-US-00005 or the text next to it |
| bf_6 | paraxial image distance from the last surface | position 6, object at 200 mm | 1 | mm | 0.0674 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, none, 13, 14, 15, 16, 17, 18, 19, 20.
- The printed angle is the full field; half of it is given here.
- The settings for a near object are printed too: focal length, F-number and field are not printed
  for them.
