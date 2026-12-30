# Zoom lens, 6 elements, 4.63 to 25 mm, f/3.41 to 6.84

- lens: US8547646B2/table-3
- source: US8547646B2
- example: TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 25
- f_number: 3.41 to 6.84
- half_field_deg: 39.92 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 6 elements
and 6 aspheric surfaces. The focal length is 4.63 to 25 mm at f/3.41 to 6.84, with a half field of
39.92 to 8.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.41 | 39.92 | 16.706 | 4.2423 | 2.1609 |
| 2 | 10.19 | 5.24 | 20.82 | 6.0276 | 9.4317 | 1.95 |
| 3 | 25 | 6.84 | 8.81 | 0.61 | 22.6106 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.19787 | 0.5 | 1.886172 / 38.1979 | element 1 |
| 2 | 6.69173 | 1.49991 | air |  |
| 3 | 9.19681 | 1.527165 | 2.0988 / 16.753 | element 2, asphere |
| 4 | 12.78361 | d4 | air | asphere |
| 5 | 5.46607 | 1.339579 | 1.589130 / 61.2 | element 3, asphere |
| 6 | -29.44015 | 0.1 | air | asphere |
| 7 | 7.16448 | 1.450219 | 1.865187 / 41.9261 | element 4 |
| 8 | -9.06671 | 0.4 | 1.678397 / 30.5663 | element 5 |
| 9 | 3.19571 | 0.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -36.45094 | 1.617502 | 1.531200 / 56.51 | element 6, asphere |
| 12 | -7.95532 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.516798 / 64.1983 | prism, filter or cover glass |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.516798 / 64.1983 | prism, filter or cover glass |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -3.20181E-04 | -4.12425E-08 | 2.09251E-07 | -4.27566E-09 |
| 4 | -1 | -6.12973E-04 | 3.18862E-06 | 1.61835E-07 | -7.19243E-09 |
| 5 | -3.636493 | 1.81246E-03 | -8.1833E-05 | 1.03039E-06 | -1.01967E-07 |
| 6 | -1 | 3.4584E-04 | -1.62244E-05 | 4.82313E-07 | -1.81589E-07 |
| 11 | -1 | -3.46772E-04 | -2.87908E-06 | 3.83205E-06 | -2.18277E-08 |
| 12 | -1 | -9.1825E-05 | 2.48768E-05 | -3.56957E-07 | 1.43644E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.0125 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.19 | mm | 0.0408 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.0093 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 25 | mm | 0.1 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.0347 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, none, 11, 12, 13, 14, 15, 16.
- The printed angle is the full field; half of it is given here.
