# Zoom lens, 13 elements, 3.605 to 101.914 mm, f/1.39 to 3.8

- lens: US9557541B2/embodiment-1
- source: US9557541B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.605 to 101.914
- f_number: 1.39 to 3.8
- half_field_deg: 34.2 to 1.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system and photographing
apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 3.605 to 101.914 mm at
f/1.39 to 3.8, with a half field of 34.2 to 1.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.175 behind surface 15, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 3.605 | 1.39 | 34.2 | 0.65 | 28.16 | 7.719 | 5.371 |
| 2 | 37.849 | 3.07 | 3.7 | 23.028 | 5.782 | 3.093 | 9.998 |
| 3 | 101.914 | 3.8 | 1.38 | 26.956 | 1.855 | 11.795 | 1.296 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.782 | 1.4 | 1.8 / 29.84 | element 1 |
| 2 | 35.245 | 7.21 | 1.497 / 81.61 | element 2 |
| 3 | -699.798 | 0.2 | air |  |
| 4 | 37.959 | 4.74 | 1.497 / 81.61 | element 3 |
| 5 | 295.265 | 0.15 | air |  |
| 6 | 29.581 | 3.43 | 1.6968 / 55.46 | element 4 |
| 7 | 75.598 | d7 | air |  |
| 8 | 56.892 | 0.8 | 1.883 / 40.81 | element 5 |
| 9 | 6.049 | 3.554 | air |  |
| 10 | -15.022 | 0.6 | 1.883 / 40.81 | element 6 |
| 11 | 32.341 | 0.15 | air |  |
| 12 | 15.789 | 3.4 | 1.84666 / 23.78 | element 7 |
| 13 | -15.789 | 0.6 | 1.7725 / 49.62 | element 8 |
| 14 | 656.588 | d14 | air |  |
| 15 | 15 | 0.35 | air |  |
| 16 | 10.655 | 3.94 | 1.68997 / 53 | element 9, asphere |
| 17 | -531.095 | 0.255 | air |  |
| 18 | 12.414 | 2.13 | 1.58913 / 61.25 | element 10 |
| 19 | 32.968 | 0.88 | 1.8 / 29.84 | element 11 |
| 20 | 7.507 | d20 | air |  |
| 21 | 11.243 | 4.05 | 1.58913 / 61 | element 12, asphere |
| 22 | -8.233 | 0.65 | 1.84666 / 23.78 | element 13 |
| 23 | -14.994 | d23 | air |  |
| 24 | infinity | 2.41 | 1.51633 / 64.14 |  |
| 25 | infinity | 2.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -9.45E-05 | -1.93E-07 | -6.11E-09 | -4.4E-12 |
| 21 | 0 | -8.93E-05 | -2.22E-06 | 1.72E-07 | -3.74E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.605 | mm | 0.0144 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.131 | mm | 0.0365 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 37.849 | mm | 0.151 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.914 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
