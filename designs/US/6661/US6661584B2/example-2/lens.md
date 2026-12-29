# Zoom lens, 11 elements, 38.9 to 150.4 mm, f/4.6 to 11.7

- lens: US6661584B2/example-2
- source: US6661584B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 150.4
- f_number: 4.6 to 11.7
- half_field_deg: 29.1 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 38.9 to 150.4 mm at f/4.6 to 11.7,
with a half field of 29.1 to 8.2 degrees. The table gives 3 positions.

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
| 1 | 38.9 | 4.6 | 29.1 | 1.29 | 4.71 | 15.13 | 7.398017 |
| 2 | 66.1 | not given | not given | 5.91 | 5.34 | 8.99 | 24.982201 |
| 3 | 150.4 | 11.7 | 8.2 | 13.4 | 4.91 | 2.64 | 74.38802 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.851 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | -28.711 | 0.12 | air |  |
| 3 | 37.815 | 2.4 | 1.48749 / 70.2 | element 2 |
| 4 | -33.376 | d4 | air |  |
| 5 | -25.829 | 1.04 | 1.772499 / 49.6 | element 3 |
| 6 | 58.994 | 0.81 | air |  |
| 7 | 127.773 | 2.4 | 1.761821 / 26.5 | element 4 |
| 8 | -23.911 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -12.669 | 0.7 | 1.800999 / 35 | element 5 |
| 11 | -21.686 | 1.32 | air |  |
| 12 | -41.245 | 2.73 | 1.48749 / 70.2 | element 6 |
| 13 | -18.638 | 0.12 | air |  |
| 14 | 56.477 | 0.9 | 1.846659 / 23.8 | element 7 |
| 15 | 23.042 | 4.37 | 1.583126 / 59.4 | element 8 |
| 16 | -19.861 | d16 | air | asphere |
| 17 | -41.762 | 2.9 | 1.84666 / 23.8 | element 9 |
| 18 | -20.565 | 0.59 | air |  |
| 19 | -22.536 | 1.3 | 1.772499 / 49.6 | element 10 |
| 20 | 584.277 | 3.85 | air |  |
| 21 | -20.418 | 1.5 | 1.772499 / 49.6 | element 11 |
| 22 | -144.439 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 1.43847E-05 | 5.31788E-08 | -1.14246E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 66.1 | mm | 0.264 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 150.4 | mm | 0.602 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
