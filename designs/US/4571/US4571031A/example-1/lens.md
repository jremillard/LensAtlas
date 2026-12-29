# Zoom lens, 13 elements, 29.052 to 82.042 mm, f/4 to 4.5

- lens: US4571031A/example-1
- source: US4571031A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.052 to 82.042
- f_number: 4 to 4.5
- half_field_deg: 36.65 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom objective". It has 13
elements and one aspheric surface. The focal length is 29.052 to 82.042 mm at f/4 to 4.5, with a
half field of 36.65 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d21 | d26 |
|---|---|---|---|---|---|---|
| 1 | 29.052 | 4 | 36.65 | 45.618 | 0.454 | 36.791993 |
| 2 | 55.469 | not given | not given | 12.506 | 5.82 | 50.131226 |
| 3 | 82.042 | 4.5 | 14.8 | 0.633 | 10.975 | 62.935475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.544 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 22.673 | 6.07 | air |  |
| 3 | 61.638 | 3 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 81.598 | 1.39 | air |  |
| 5 | 238.386 | 1.7 | 1.83481 / 42.7 | element 3 |
| 6 | 33.614 | 2.7 | air |  |
| 7 | 72.177 | 2.02 | 1.69895 / 30.1 | element 4 |
| 8 | 110.09 | 0.13 | air |  |
| 9 | 34.565 | 3.68 | 1.80518 / 25.4 | element 5 |
| 10 | 81.966 | d10 | air |  |
| 11 | 37.291 | 3.64 | 1.804 / 46.6 | element 6 |
| 12 | 243.584 | 1.55 | air |  |
| 13 | infinity | 1.19 | air | stop |
| 14 | 24.572 | 3.55 | 1.6968 / 55.5 | element 7 |
| 15 | 44.859 | 0.13 | air |  |
| 16 | 23.02 | 2.78 | 1.62299 / 58.2 | element 8 |
| 17 | 45.65 | 1.26 | air |  |
| 18 | 204.988 | 2.22 | 1.84666 / 23.9 | element 9 |
| 19 | 16.611 | 2.64 | air |  |
| 20 | 67.946 | 3.48 | 1.72 / 43.7 | element 10 |
| 21 | -50.125 | d21 | air |  |
| 22 | 209.186 | 4.32 | 1.5927 / 35.3 | element 11 |
| 23 | -37.197 | 1.44 | 1.83481 / 42.7 | element 12 |
| 24 | 41.36 | 2.3 | air |  |
| 25 | 51.935 | 3.18 | 1.5927 / 35.3 | element 13 |
| 26 | -118.841 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.454E-06 | -3.294E-09 | 2.869E-11 | -2.486E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.052 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 55.469 | mm | 0.222 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 82.042 | mm | 0.328 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
