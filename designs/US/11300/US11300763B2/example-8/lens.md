# Telephoto lens, 21 elements, 390.15 mm, f/2.91

- lens: US11300763B2/example-8
- source: US11300763B2
- example: Example 8, in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.15
- f_number: 2.91
- half_field_deg: 3.17
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus".
It has 21 elements and one aspheric surface. The focal length is 390.15 mm at f/2.91, with a half
field of 3.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.301 | 13.28 | 1.59349 / 67 | element 1 |
| 2 | -3954.67 | 153.07 | air | asphere |
| 3 | 123.739 | 11.9 | 1.43387 / 95.1 | element 2 |
| 4 | -164.195 | 0.28 | air |  |
| 5 | -159.815 | 2 | 1.85478 / 24.8 | element 3 |
| 6 | 196.442 | 0.2 | air |  |
| 7 | 91.799 | 12.22 | 1.43387 / 95.1 | element 4 |
| 8 | -143.545 | 0.2 | air |  |
| 9 | -151.037 | 2.1 | 1.8042 / 46.5 | element 5 |
| 10 | 686.188 | 3.66 | air |  |
| 11 | 70.494 | 9.66 | 1.43387 / 95.1 | element 6 |
| 12 | -1026.781 | 0.2 | air |  |
| 13 | 74.99 | 2.2 | 1.5604 / 44.7 | element 7 |
| 14 | 42.795 | 11.82 | air |  |
| 15 | infinity | 11.42 | air | stop |
| 16 | 60.563 | 5.77 | 1.66305 / 33.7 | element 8 |
| 17 | 522.937 | 4.4 | air |  |
| 18 | 96.483 | 4 | 1.84666 / 23.8 | element 9 |
| 19 | -496.627 | 1.5 | 1.79576 / 44.7 | element 10 |
| 20 | 38.172 | 5.68 | air |  |
| 21 | 99.376 | 4.45 | 1.84666 / 23.8 | element 11 |
| 22 | -106.119 | 1.1 | 1.66368 / 49 | element 12 |
| 23 | 58.316 | 2.94 | air |  |
| 24 | -153.332 | 1.1 | 1.74914 / 51.9 | element 13 |
| 25 | 73.206 | 4.58 | air |  |
| 26 | 34.594 | 3.64 | 1.497 / 81.5 | element 14 |
| 27 | 76.678 | 1.18 | air |  |
| 28 | 239.545 | 1.1 | 1.98493 / 30.2 | element 15 |
| 29 | 44.613 | 4.78 | 1.84666 / 23.8 | element 16 |
| 30 | -375.542 | 18.48 | air |  |
| 31 | -48.459 | 1.1 | 1.43875 / 94.7 | element 17 |
| 32 | 25.822 | 11.79 | 1.62004 / 36.3 | element 18 |
| 33 | -267.592 | 0.2 | air |  |
| 34 | 61.776 | 11.45 | 1.6134 / 44.3 | element 19 |
| 35 | -34.301 | 1.1 | 1.95906 / 17.5 | element 20 |
| 36 | -117.04 | 12.31 | air |  |
| 37 | -28.824 | 1.1 | 1.94595 / 18 | element 21 |
| 38 | -42.636 | 32.316296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.4962E-09 | -4.48946E-14 | -9.10918E-18 | 8.90247E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.15 | mm | 1.56 | printed | lens table of Example 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 32.32 | mm | 0.195 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
