# Zoom lens, 9 elements, 4.45 to 43.64 mm, f/3.23 to 6.57

- lens: US9519125B2/embodiment-2
- source: US9519125B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 43.64
- f_number: 3.23 to 6.57
- half_field_deg: 41.43 to 5.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
having the same". It has 9 elements and 6 aspheric surfaces. The focal length is 4.45 to 43.64 mm at
f/3.23 to 6.57, with a half field of 41.43 to 5.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 3.23 | 41.43 | 0.73 | 13.79 | 3.39 | 3.65 |
| 2 | 15.65 | 5.37 | 14.1 | 8.58 | 4.91 | 11.73 | 2.82 |
| 3 | 43.64 | 6.57 | 5.15 | 17.62 | 0.5 | 15.99 | 2.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.254 | 0.68 | 2.001 / 29.13 | element 1 |
| 2 | 12.097 | 3.28 | 1.6968 / 55.46 | element 2 |
| 3 | 281.268 | d3 | air |  |
| 4 | -89.788 | 0.5 | 1.8061 / 40.73 | element 3 |
| 5 | 5.42 | 1.98 | air |  |
| 6 | 21.71 | 0.7 | 1.5312 / 56.51 | element 4, asphere |
| 7 | 8.348 | 0.1 | air | asphere |
| 8 | 7.784 | 1.25 | 2.1042 / 17.02 | element 5 |
| 9 | 11.939 | d9 | air |  |
| 10 | 5.096 | 2 | 1.5892 / 60.62 | element 6, asphere |
| 11 | -13.511 | 0.14 | air | asphere |
| 12 | 6.605 | 1.2 | 1.8061 / 33.27 | element 7 |
| 13 | -20.703 | 0.36 | 1.8052 / 25.46 | element 8 |
| 14 | 3.5 | d14 | air |  |
| 15 | 33.894 | 1.7 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -13.774 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 19.5008 | -1.73827E-03 | 8.16525E-05 | -2.49837E-06 | 3.60277E-08 |
| 7 | 1.2216 | -2.17378E-03 | 1.01474E-04 | -3.87181E-06 | 6.07659E-08 |
| 10 | -0.62128 | -3.28639E-04 | -1.0508E-05 | 4.41536E-06 | 0 |
| 11 | -10.32713 | 1.05232E-04 | 1.67796E-05 | -5.97666E-07 | 6.53692E-07 |
| 15 | 1.65065 | 1.16771E-03 | -1.23913E-04 | 5.50787E-06 | -1.09753E-07 |
| 16 | -2.964988 | 1.543685E-03 | -1.6708E-04 | 6.70901E-06 | -1.1873E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15.65 | mm | 0.0626 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 43.64 | mm | 0.175 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
