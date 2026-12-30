# Zoom lens, 12 elements, 10 to 40 mm, f/2.4

- lens: US5251069A/example-8
- source: US5251069A
- example: Example 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 40
- f_number: 2.4
- half_field_deg: 22.2 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 12 elements and
one aspheric surface. The focal length is 10 to 40 mm at f/2.4, with a half field of 22.2 to 5.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.4 | 22.2 | 1 | 24.85 | 1 | 4.14647 |
| 2 | 20 | 2.4 | 11.1 | 15.21 | 1 | 10.67 | 4.142069 |
| 3 | 40 | 2.4 | 5.6 | 24.89 | 1 | 0.98 | 4.14557 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.599 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 39.34 | 7 | 1.62041 / 60.3 | element 2 |
| 3 | -685.764 | 0.1 | air |  |
| 4 | 37.832 | 4.7 | 1.6583 / 57.3 | element 3 |
| 5 | 144.178 | d5 | air |  |
| 6 | 901.443 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 11.335 | 3.77 | air |  |
| 8 | -68.435 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 29.457 | 0 | air |  |
| 10 | 18.251 | 2.8 | 1.80518 / 25.4 | element 6 |
| 11 | 243.228 | d11 | air |  |
| 12 | -18.903 | 1 | 1.80518 / 25.4 | element 7 |
| 13 | -23.741 | d13 | air |  |
| 14 | 14.625 | 2 | 1.7725 / 49.6 | element 8 |
| 15 | -78.864 | 6.6 | air | stop |
| 16 | -9.569 | 1 | 1.80518 / 25.4 | element 9 |
| 17 | 49.906 | 0.35 | air |  |
| 18 | -663.895 | 3 | 1.7725 / 49.6 | element 10 |
| 19 | -13.6 | 0 | air |  |
| 20 | 20.299 | 3 | 1.6968 / 55.5 | element 11 |
| 21 | -86.82 | 10.66 | air |  |
| 22 | 12.131 | 2 | 1.49176 / 57.4 | element 12, asphere |
| 23 | 11.433 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | -2.358 | -4.6588125E-04 | -1.9610156E-05 | 2.2914219E-07 | -2.0033789E-08 |
| 23 | -0.8667 | -5.349825E-04 | -1.4864906E-05 | -7.6494844E-07 | 9.8121094E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
