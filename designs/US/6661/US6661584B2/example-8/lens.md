# Zoom lens, 11 elements, 39.1 to 155.5 mm, f/4.95 to 12.26

- lens: US6661584B2/example-8
- source: US6661584B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 155.5
- f_number: 4.95 to 12.26
- half_field_deg: 29 to 7.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 39.1 to 155.5 mm at f/4.95 to
12.26, with a half field of 29 to 7.9 degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.95 | 29 | 0.53 | 5.36 | 10.19 | 9.007844 |
| 2 | 59.2 | not given | not given | 3.39 | 5.03 | 6.75 | 21.704328 |
| 3 | 155.5 | 12.26 | 7.9 | 13.6 | 5.51 | 0.83 | 70.273711 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.774 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -28.505 | 0.12 | air |  |
| 3 | 34.405 | 2.4 | 1.48749 / 70.2 | element 2 |
| 4 | -34.405 | d4 | air |  |
| 5 | -30.555 | 0.7 | 1.804 / 46.6 | element 3 |
| 6 | 172.837 | 1.23 | air |  |
| 7 | 557.79 | 1.4 | 1.84666 / 23.9 | element 4 |
| 8 | -37.266 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -11.736 | 0.9 | 1.66532 / 55.4 | element 5, asphere |
| 11 | -25.382 | 1.27 | air |  |
| 12 | -33.998 | 1.95 | 1.48749 / 70.2 | element 6 |
| 13 | -11.031 | 0.85 | air |  |
| 14 | 23.961 | 0.8 | 1.84666 / 23.9 | element 7 |
| 15 | 14.296 | 4 | 1.51633 / 64.2 | element 8 |
| 16 | -30.694 | d16 | air |  |
| 17 | -39.034 | 2.65 | 1.84666 / 23.9 | element 9 |
| 18 | -16.523 | 0.13 | air |  |
| 19 | -19.357 | 1.15 | 1.772499 / 49.6 | element 10 |
| 20 | 94.18 | 4.35 | air |  |
| 21 | -14.104 | 1.25 | 1.772499 / 49.6 | element 11 |
| 22 | -50.405 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -4.47988E-05 | -7.10101E-07 | -1.14534E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 59.2 | mm | 0.237 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 155.5 | mm | 0.622 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
