# Zoom lens, 11 elements, 38.7 to 151.2 mm, f/4.63 to 12.8

- lens: US6661584B2/example-10
- source: US6661584B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 151.2
- f_number: 4.63 to 12.8
- half_field_deg: 29.2 to 8.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 38.7 to 151.2 mm at f/4.63 to 12.8,
with a half field of 29.2 to 8.15 degrees. The table gives 3 positions.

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
| 1 | 38.7 | 4.63 | 29.2 | 0.63 | 4.91 | 10.43 | 9.25885 |
| 2 | 57.01 | not given | not given | 4.29 | 4.22 | 6.83 | 21.278107 |
| 3 | 151.2 | 12.8 | 8.15 | 11.93 | 5.94 | 0.82 | 74.967829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.591 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -34.005 | 0.12 | air |  |
| 3 | 35.795 | 2.25 | 1.48749 / 70.2 | element 2 |
| 4 | -35.795 | d4 | air |  |
| 5 | -27.682 | 1.09 | 1.772499 / 49.6 | element 3 |
| 6 | 191.36 | 0.98 | air |  |
| 7 | 4979.008 | 1.5 | 1.805181 / 25.4 | element 4 |
| 8 | -29.388 | 0.98 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -12.501 | 0.9 | 1.73077 / 40.6 | element 5, asphere |
| 11 | -25.736 | 1.98 | air |  |
| 12 | -31.32 | 2.23 | 1.48749 / 70.2 | element 6 |
| 13 | -11.033 | 0.1 | air |  |
| 14 | 27.124 | 0.9 | 1.84666 / 23.9 | element 7 |
| 15 | 16.9 | 3.96 | 1.51633 / 64.2 | element 8 |
| 16 | -34.92 | d16 | air |  |
| 17 | -44.517 | 2.45 | 1.84666 / 23.9 | element 9 |
| 18 | -18.8 | 0.1 | air |  |
| 19 | -24.521 | 1.2 | 1.772499 / 49.6 | element 10 |
| 20 | 90.405 | 4.63 | air |  |
| 21 | -14.154 | 1.35 | 1.772499 / 49.6 | element 11 |
| 22 | -52.584 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -5.24418E-05 | -6.15654E-07 | -3.20819E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 57.01 | mm | 0.228 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 151.2 | mm | 0.605 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
