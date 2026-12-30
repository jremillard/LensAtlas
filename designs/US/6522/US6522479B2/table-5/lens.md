# Zoom lens, 20 elements, 8.3 to 120.2 mm, f/1.74 to 2.14

- lens: US6522479B2/table-5
- source: US6522479B2
- example: Table 5, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.3 to 120.2
- f_number: 1.74 to 2.14
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 20 elements and one
aspheric surface. The focal length is 8.3 to 120.2 mm at f/1.74 to 2.14. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d40 |
|---|---|---|---|---|---|---|---|
| 1 | 8.3 | 1.74 | not given | 0.8 | 50.33 | 4.37 | 7.135138 |
| 2 | 120.2 | 2.14 | not given | 49.02 | 4.05 | 2.43 | 7.140033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -208.32 | 2.25 | 1.80517 / 25.4 | element 1 |
| 2 | 143.9 | 6.01 | air |  |
| 3 | 521.99 | 6.17 | 1.43387 / 95.1 | element 2 |
| 4 | -191.41 | 0.12 | air |  |
| 5 | 273.76 | 7.84 | 1.43387 / 95.1 | element 3 |
| 6 | -161.35 | 6.65 | air |  |
| 7 | 121.98 | 7.84 | 1.603 / 65.4 | element 4 |
| 8 | -373.91 | 0.12 | air |  |
| 9 | 60.177 | 6.56 | 1.741 / 52.6 | element 5 |
| 10 | 163 | d10 | air |  |
| 11 | 49.253 | 0.8 | 1.8348 / 42.7 | element 6 |
| 12 | 14.164 | 5.79 | air |  |
| 13 | -55.261 | 0.75 | 1.816 / 46.6 | element 7 |
| 14 | 32.398 | 2.93 | air |  |
| 15 | 27.337 | 4.77 | 1.80517 / 25.4 | element 8 |
| 16 | -35.336 | 0.44 | air |  |
| 17 | -27.753 | 0.75 | 1.816 / 46.6 | element 9 |
| 18 | 123.95 | d18 | air |  |
| 19 | -25.646 | 0.81 | 1.755 / 52.3 | element 10 |
| 20 | 53.347 | 2.4 | 1.84665 / 23.9 | element 11 |
| 21 | -317.42 | d21 | air |  |
| 22 | infinity | 1.94 | air | stop |
| 23 | 157.066 | 4.77 | 1.575 / 41.5 | element 12, asphere |
| 24 | -33.632 | 1.42 | air |  |
| 25 | 47.478 | 7 | 1.48749 / 70.4 | element 13 |
| 26 | -34.961 | 1.25 | 1.80609 / 40.9 | element 14 |
| 27 | -150.871 | 1 | air |  |
| 28 | 49.448 | 5.48 | 1.48749 / 70.4 | element 15 |
| 29 | -81.592 | 0.12 | air |  |
| 30 | 38.369 | 6.67 | 1.51453 / 54.7 | element 16 |
| 31 | -38.005 | 1.3 | 1.834 / 37.1 | element 17 |
| 32 | 22.963 | 2.27 | air |  |
| 33 | 35.939 | 9.01 | 1.51824 / 58.9 | element 18 |
| 34 | -23.203 | 1.25 | 1.804 / 46.6 | element 19 |
| 35 | -119.171 | 0.36 | air |  |
| 36 | 45.909 | 8.78 | 1.48749 / 70.4 | element 20 |
| 37 | -30.304 | 0 | air |  |
| 38 | infinity | 33 | 1.58266 / 46.4 |  |
| 39 | infinity | 13.2 | 1.51633 / 64 |  |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | -0.000459 | -7.162937E-07 | 7.330643E-10 | 7.277318E-13 | -1.474951E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3 | mm | 0.051 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 120.2 | mm | 0.481 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 24 is printed as -36.632 and taken as -33.632. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
