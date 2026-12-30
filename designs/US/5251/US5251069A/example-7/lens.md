# Zoom lens, 11 elements, 10 to 40 mm, f/2.4

- lens: US5251069A/example-7
- source: US5251069A
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 40
- f_number: 2.4
- half_field_deg: 22.3 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 11 elements and
one aspheric surface. The focal length is 10 to 40 mm at f/2.4, with a half field of 22.3 to 5.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 10 | 2.4 | 22.3 | 1 | 22.85 | 3.829308 |
| 2 | 20 | 2.4 | 11 | 15.52 | 15.48 | 3.828093 |
| 3 | 40 | 2.4 | 5.6 | 22.78 | 0.72 | 3.829025 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.694 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 37.958 | 8 | 1.62041 / 60.3 | element 2 |
| 3 | -500 | 0.1 | air |  |
| 4 | 36.815 | 4.96 | 1.666 / 56.9 | element 3 |
| 5 | 173.484 | d5 | air |  |
| 6 | -554.81 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 11.416 | 3.52 | air |  |
| 8 | -55.561 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 24.419 | 0 | air |  |
| 10 | 17.395 | 2.8 | 1.80518 / 25.4 | element 6 |
| 11 | 1326.514 | d11 | air |  |
| 12 | 13.456 | 2 | 1.7725 / 49.6 | element 7 |
| 13 | -1190.2 | 6.46 | air | stop |
| 14 | -10.467 | 1 | 1.80518 / 25.4 | element 8 |
| 15 | 21.233 | 0.38 | air |  |
| 16 | 48.326 | 3 | 1.748 / 52.9 | element 9 |
| 17 | -14.443 | 3.29 | air |  |
| 18 | 23.127 | 3.6 | 1.6968 / 55.5 | element 10 |
| 19 | -34.62 | 9.22 | air |  |
| 20 | 8.348 | 2 | 1.49176 / 57.4 | element 11, asphere |
| 21 | 7.774 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -1.4803 | -9.6124875E-06 | -1.0790938E-05 | 2.9441875E-07 | -1.2693965E-08 |
| 21 | -0.5621 | -2.373825E-04 | -5.5681875E-06 | -3.0791016E-07 | -7.9271484E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
