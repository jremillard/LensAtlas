# Zoom lens, 11 elements, 38.8 to 150.4 mm, f/4.6 to 11.2

- lens: US6661584B2/example-1
- source: US6661584B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8 to 150.4
- f_number: 4.6 to 11.2
- half_field_deg: 29.15 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 38.8 to 150.4 mm at f/4.6 to 11.2,
with a half field of 29.15 to 8.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 38.8 | 4.6 | 29.15 | 1.35 | 4.36 | 14.4 | 7.535511 |
| 2 | 61.1 | not given | not given | 4.94 | 4.41 | 9.18 | 22.442137 |
| 3 | 150.4 | 11.2 | 8.2 | 13.07 | 4.84 | 2.09 | 74.396957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.121 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -29.095 | 0.12 | air |  |
| 3 | 34.993 | 2.6 | 1.48749 / 70.2 | element 2 |
| 4 | -34.993 | d4 | air |  |
| 5 | -28.386 | 1 | 1.772499 / 49.6 | element 3 |
| 6 | 67.752 | 0.89 | air |  |
| 7 | 305.983 | 1.7 | 1.805181 / 25.4 | element 4 |
| 8 | -25.451 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -12.495 | 0.8 | 1.834 / 37.2 | element 5 |
| 11 | -21.729 | 1.96 | air |  |
| 12 | -48.167 | 2.46 | 1.48749 / 70.2 | element 6 |
| 13 | -17.117 | 0.18 | air |  |
| 14 | 50.923 | 0.9 | 1.84666 / 23.9 | element 7 |
| 15 | 21.439 | 3.8 | 1.583126 / 59.4 | element 8 |
| 16 | -22.089 | d16 | air | asphere |
| 17 | -39.736 | 2.8 | 1.84666 / 23.9 | element 9 |
| 18 | -19.114 | 0.51 | air |  |
| 19 | -20.723 | 1.3 | 1.772499 / 49.6 | element 10 |
| 20 | 1078.462 | 3.86 | air |  |
| 21 | -19.439 | 1.45 | 1.772499 / 49.6 | element 11 |
| 22 | -112.388 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 1.09309E-05 | 1.01988E-07 | -8.56331E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8 | mm | 0.155 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 61.1 | mm | 0.244 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 150.4 | mm | 0.602 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
