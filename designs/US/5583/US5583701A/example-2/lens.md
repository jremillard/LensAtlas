# Zoom lens, 16 elements, 35.717 to 74.475 mm, f/2.85

- lens: US5583701A/example-2
- source: US5583701A
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.717 to 74.475
- f_number: 2.85
- half_field_deg: 31.2 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
one aspheric surface. The focal length is 35.717 to 74.475 mm at f/2.85, with a half field of 31.2
to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.717 | 2.85 | 31.2 | 1.326 | 12.243 | 11.588 | 1.443 | 47.254754 |
| 2 | 53.398 | 2.85 | 22.1 | 9.257 | 5.914 | 5.643 | 15.772 | 47.253379 |
| 3 | 74.475 | 2.85 | 16.2 | 16.471 | 1.352 | 1.463 | 25.721 | 47.254399 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.7668 | 2.0549 | 1.84666 / 23.88 | element 1 |
| 2 | 77.29 | 6.8326 | 1.6968 / 55.52 | element 2 |
| 3 | -293.462 | 0.0843 | air |  |
| 4 | 38.0726 | 5.1178 | 1.497 / 81.61 | element 3 |
| 5 | 74.4884 | d5 | air |  |
| 6 | 61.5341 | 1.7053 | 1.83481 / 42.72 | element 4 |
| 7 | 19.6471 | 4.5023 | air |  |
| 8 | 188.3594 | 1.8519 | 1.7432 / 49.31 | element 5 |
| 9 | 32.0414 | 0.3775 | air |  |
| 10 | 27.1881 | 3.0843 | 1.84666 / 23.88 | element 6 |
| 11 | 41.2804 | 3.6191 | air |  |
| 12 | -28.2995 | 1.7337 | 1.6779 / 55.33 | element 7 |
| 13 | -387.5111 | 0.1002 | air |  |
| 14 | 124.3376 | 2.6702 | 1.80518 / 25.43 | element 8 |
| 15 | -68.3354 | d15 | air |  |
| 16 | infinity | 0.9616 | air | stop |
| 17 | 143.0486 | 2.4698 | 1.83481 / 42.72 | element 9 |
| 18 | -126.3356 | 0.0877 | air |  |
| 19 | 80.9273 | 2.773 | 1.863 / 41.53 | element 10 |
| 20 | -1849.3583 | 3.1786 | air |  |
| 21 | -33.5197 | 1.7435 | 1.80518 / 25.43 | element 11 |
| 22 | -96.8402 | d22 | air |  |
| 23 | 55.6734 | 4.5137 | 1.83481 / 42.72 | element 12 |
| 24 | -143.5572 | 2.9238 | air |  |
| 25 | 2041.749 | 2.0717 | 1.80518 / 25.43 | element 13 |
| 26 | 38.2991 | 2.6238 | air | asphere |
| 27 | 635.9022 | 3.7802 | 1.7432 / 49.31 | element 14 |
| 28 | -47.7137 | d28 | air |  |
| 29 | 113.3607 | 5.1207 | 1.713 / 53.84 | element 15 |
| 30 | -68.8494 | 1.8242 | air |  |
| 31 | -43.8093 | 1.8209 | 1.80518 / 25.43 | element 16 |
| 32 | -88.4059 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | 0 | 1.8137E-09 | 1.4884E-11 | -4.849E-14 | -7.4448E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.717 | mm | 0.143 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 53.398 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 74.475 | mm | 0.298 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
