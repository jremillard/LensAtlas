# Zoom lens, 13 elements, 3.605 to 101.9 mm, f/1.41 to 3.93

- lens: US9557541B2/embodiment-3
- source: US9557541B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.605 to 101.9
- f_number: 1.41 to 3.93
- half_field_deg: 34.2 to 1.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system and photographing
apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 3.605 to 101.9 mm at
f/1.41 to 3.93, with a half field of 34.2 to 1.38 degrees. The table gives 3 positions.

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
| 1 | 3.605 | 1.41 | 34.2 | 0.65 | 29.875 | 7.026 | 5.841 |
| 2 | 37.87 | 3.06 | 3.7 | 24.705 | 5.821 | 3.226 | 9.641 |
| 3 | 101.9 | 3.93 | 1.38 | 28.649 | 1.876 | 11.567 | 1.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.96 | 1.4 | 1.8 / 29.84 | element 1 |
| 2 | 41.257 | 7.57 | 1.497 / 81.61 | element 2 |
| 3 | -271.118 | 0.2 | air |  |
| 4 | 44.556 | 4.69 | 1.497 / 81.61 | element 3 |
| 5 | -1138.7 | 0.15 | air |  |
| 6 | 28.439 | 3.34 | 1.6968 / 55.46 | element 4 |
| 7 | 64 | d7 | air |  |
| 8 | 54.584 | 0.8 | 1.883 / 40.81 | element 5 |
| 9 | 6.531 | 3.167 | air |  |
| 10 | -17.954 | 0.6 | 1.883 / 40.81 | element 6 |
| 11 | 26.323 | 1.133 | air |  |
| 12 | 18.64 | 2.94 | 1.84666 / 23.78 | element 7 |
| 13 | -18.64 | 0.6 | 1.7725 / 49.62 | element 8 |
| 14 | 700 | d14 | air |  |
| 15 | 15 | 0.35 | air |  |
| 16 | 11.58 | 3.96 | 1.68997 / 53 | element 9, asphere |
| 17 | -78.58 | 1.307 | air |  |
| 18 | 19.911 | 2.24 | 1.58913 / 61.25 | element 10 |
| 19 | 230.8 | 0.88 | 1.8 / 29.84 | element 11 |
| 20 | 8.985 | d20 | air |  |
| 21 | 11.393 | 4.02 | 1.58913 / 61 | element 12, asphere |
| 22 | -8.193 | 0.65 | 1.84666 / 23.78 | element 13 |
| 23 | -14.023 | d23 | air |  |
| 24 | infinity | 2.41 | 1.51633 / 64.14 |  |
| 25 | infinity | 2.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -9.44E-05 | 2.43E-07 | -1.71E-08 | 1.35E-10 |
| 21 | 0 | -1.11E-04 | -1.56E-06 | 1.03E-07 | -2.26E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.605 | mm | 0.0144 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.601 | mm | 0.0384 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 37.87 | mm | 0.151 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
