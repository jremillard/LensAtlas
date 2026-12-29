# Zoom lens, 11 elements, 38 to 150.7 mm, f/4.95 to 12.05

- lens: US6661584B2/example-9
- source: US6661584B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 150.7
- f_number: 4.95 to 12.05
- half_field_deg: 29.65 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 38 to 150.7 mm at f/4.95 to 12.05,
with a half field of 29.65 to 8.2 degrees. The table gives 3 positions.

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
| 1 | 38 | 4.95 | 29.65 | 0.55 | 5.25 | 10.73 | 8.646956 |
| 2 | 56.94 | not given | not given | 3.72 | 5.02 | 7.19 | 20.9253 |
| 3 | 150.7 | 12.05 | 8.2 | 16.6 | 5.76 | 0.81 | 66.505595 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.775 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -30.846 | 0.12 | air |  |
| 3 | 38.085 | 2.2 | 1.48749 / 70.2 | element 2 |
| 4 | -38.085 | d4 | air |  |
| 5 | -29.394 | 0.7 | 1.772499 / 49.6 | element 3 |
| 6 | 318.288 | 1.28 | air |  |
| 7 | 1348.363 | 1.4 | 1.84666 / 23.9 | element 4 |
| 8 | -40.778 | 0.7 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -12.406 | 0.9 | 1.66532 / 55.4 | element 5, asphere |
| 11 | -30.045 | 1.28 | air |  |
| 12 | -37.355 | 2 | 1.48749 / 70.2 | element 6 |
| 13 | -11.679 | 0.52 | air |  |
| 14 | 23.084 | 0.8 | 1.84666 / 23.9 | element 7 |
| 15 | 14.711 | 4.15 | 1.48749 / 70.2 | element 8 |
| 16 | -24.425 | d16 | air |  |
| 17 | -34.323 | 2.7 | 1.84666 / 23.9 | element 9 |
| 18 | -16.909 | 0.98 | air |  |
| 19 | -17.115 | 1.2 | 1.772499 / 49.6 | element 10 |
| 20 | 170.924 | 3.74 | air |  |
| 21 | -16.784 | 1.3 | 1.772499 / 49.6 | element 11 |
| 22 | -59.506 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | -4.39802E-05 | -6.34838E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 56.94 | mm | 0.228 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 150.7 | mm | 0.603 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
