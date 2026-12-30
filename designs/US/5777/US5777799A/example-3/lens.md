# Zoom lens, 10 elements, 39 to 175 mm, f/3.71 to 11.98

- lens: US5777799A/example-3
- source: US5777799A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 175
- f_number: 3.71 to 11.98
- half_field_deg: 29.2 to 6.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-lens-group zoom lens system having a
zoom ratio exceeding 3.5". It has 10 elements and 4 aspheric surfaces. The focal length is 39 to 175
mm at f/3.71 to 11.98, with a half field of 29.2 to 6.96 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.71 | 29.205 | 4 | 18.56 | 9.901379 |
| 2 | 82.61 | 7 | 14.26 | 14.94 | 7.8 | 39.616742 |
| 3 | 175 | 11.98 | 6.955 | 22.44 | 1 | 98.393376 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.051 | 1.2 | 1.834 / 37.17 | element 1 |
| 2 | 23.885 | 0.1 | air |  |
| 3 | 23.983 | 4.05 | 1.54814 / 45.78 | element 2 |
| 4 | -34.189 | 0.2 | air |  |
| 5 | 30.343 | 4.05 | 1.51742 / 52.42 | element 3 |
| 6 | -38.146 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | -18.069 | 1.2 | 1.7725 / 49.6 | element 4 |
| 9 | 16.571 | 4.15 | 1.72825 / 28.46 | element 5 |
| 10 | -31.048 | 0.2 | air |  |
| 11 | 75.99 | 4.16 | 1.56384 / 60.7 | element 6, asphere |
| 12 | -26.235 | 0.8 | air | asphere |
| 13 | -20.768 | 1.2 | 1.80518 / 25.43 | element 7 |
| 14 | 33.557 | 3.98 | 1.6968 / 55.53 | element 8 |
| 15 | -14.794 | d15 | air |  |
| 16 | -57.277 | 3.85 | 1.80518 / 25.43 | element 9, asphere |
| 17 | -23.333 | 2.94 | air |  |
| 18 | -13.492 | 1.85 | 1.72916 / 54.68 | element 10, asphere |
| 19 | 77.312 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -3.6194 | -8.6967E-06 | 1.756E-06 | -3.6618E-08 | 1.1187E-10 |
| 12 | -0.1399 | 3.8232E-05 | 2.1833E-06 | -4.719E-08 | 2.4712E-10 |
| 16 | 0.5256 | 1.2519E-05 | -1.5347E-07 | 6.898E-10 | 0 |
| 18 | -0.8268 | -1.2225E-05 | 2.9926E-07 | -1.1295E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 82.61 | mm | 0.33 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 175 | mm | 0.7 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.88 | mm | 0.0395 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.52 | mm | 0.158 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 98.16 | mm | 0.393 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A4 of surface 18: the patent prints +1.2225 x 10^-5. The minus sign is lost: with it the rays on
  the axis meet within 0.003 mm at every position, without it within 0.14 mm at 175 mm. The other
  examples also have a negative term there.
