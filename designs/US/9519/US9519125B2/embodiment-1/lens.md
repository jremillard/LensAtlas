# Zoom lens, 9 elements, 4.45 to 41.9 mm, f/3.2 to 6.48

- lens: US9519125B2/embodiment-1
- source: US9519125B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 41.9
- f_number: 3.2 to 6.48
- half_field_deg: 41.59 to 5.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
having the same". It has 9 elements and 6 aspheric surfaces. The focal length is 4.45 to 41.9 mm at
f/3.2 to 6.48, with a half field of 41.59 to 5.39 degrees. The table gives 3 positions.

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
| 1 | 4.45 | 3.2 | 41.59 | 0.72 | 13.69 | 3.47 | 3.41 |
| 2 | 13.52 | 5.16 | 16.29 | 6.36 | 4.95 | 10.92 | 3.13 |
| 3 | 41.9 | 6.48 | 5.39 | 17.51 | 0.5 | 15.78 | 2.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.289 | 0.68 | 2.001 / 29.13 | element 1 |
| 2 | 12.15 | 3.18 | 1.6968 / 55.46 | element 2 |
| 3 | 254.678 | d3 | air |  |
| 4 | -92.347 | 0.5 | 1.8061 / 40.73 | element 3 |
| 5 | 5.448 | 2.01 | air |  |
| 6 | 29.828 | 0.55 | 1.5312 / 56.51 | element 4, asphere |
| 7 | 9.247 | 0.1 | air | asphere |
| 8 | 7.942 | 1.19 | 2.1021 / 16.77 | element 5 |
| 9 | 12.469 | d9 | air |  |
| 10 | 5.075 | 1.89 | 1.5892 / 60.62 | element 6, asphere |
| 11 | -12.956 | 0.14 | air | asphere |
| 12 | 6.494 | 1.19 | 1.8061 / 33.27 | element 7 |
| 13 | -19.86 | 0.36 | 1.8052 / 25.46 | element 8 |
| 14 | 3.422 | d14 | air |  |
| 15 | 30.682 | 1.8 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -13.818 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 38 | -1.60201E-03 | 8.17344E-05 | -1.87364E-06 | 1.66404E-08 |
| 7 | 0.17418 | -1.78998E-03 | 1.06998E-04 | -3.12882E-06 | 4.05015E-08 |
| 10 | -1.11981 | -7.39083E-05 | 0 | 0 | 0 |
| 11 | -2.27722 | 2.55157E-04 | 3.98185E-07 | 2.02987E-06 | -6.36162E-07 |
| 15 | 1 | 1.10759E-03 | -1.22767E-04 | 5.97778E-06 | -1.2761E-07 |
| 16 | -2.63478 | 1.54766E-03 | -1.70393E-04 | 7.37445E-06 | -1.39654E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.52 | mm | 0.0541 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.9 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
