# Zoom lens, 13 elements, 29.093 to 82.06 mm, f/4 to 4.5

- lens: US4571031A/example-4
- source: US4571031A
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.093 to 82.06
- f_number: 4 to 4.5
- half_field_deg: 36.65 to 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom objective". It has 13
elements and one aspheric surface. The focal length is 29.093 to 82.06 mm at f/4 to 4.5, with a half
field of 36.65 to 14.75 degrees. The table gives 3 positions.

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
| 1 | 29.093 | 4 | 36.65 | 47.186 | 0.597 | 37.187996 |
| 2 | 55.376 | not given | not given | 13.109 | 6.717 | 48.527107 |
| 3 | 82.06 | 4.5 | 14.75 | 0.749 | 12.597 | 59.407337 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.307 | 1.9 | 1.804 / 46.6 | element 1 |
| 2 | 23.226 | 6 | air |  |
| 3 | 64.19 | 3 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 70.028 | 2.01 | air |  |
| 5 | 484.49 | 1.6 | 1.883 / 40.8 | element 3 |
| 6 | 36.175 | 2.57 | air |  |
| 7 | 76.671 | 2.06 | 1.78472 / 25.7 | element 4 |
| 8 | 145.509 | 0.12 | air |  |
| 9 | 35.639 | 3.72 | 1.80518 / 25.4 | element 5 |
| 10 | 86.222 | d10 | air |  |
| 11 | 34.524 | 4.26 | 1.804 / 46.6 | element 6 |
| 12 | 258.192 | 1.5 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 28.971 | 2.56 | 1.6968 / 55.5 | element 7 |
| 15 | 43.847 | 0.13 | air |  |
| 16 | 21.927 | 2.97 | 1.61765 / 55 | element 8 |
| 17 | 47.977 | 1.26 | air |  |
| 18 | 271.483 | 3.1 | 1.84666 / 23.9 | element 9 |
| 19 | 16.911 | 2.15 | air |  |
| 20 | 56.218 | 3.83 | 1.7859 / 44.2 | element 10 |
| 21 | -58.375 | d21 | air |  |
| 22 | -336.346 | 3.79 | 1.5927 / 35.3 | element 11 |
| 23 | -41.945 | 3.69 | 1.83481 / 42.7 | element 12 |
| 24 | 39.767 | 1.11 | air |  |
| 25 | 51.795 | 4.36 | 1.5927 / 35.3 | element 13 |
| 26 | -70.554 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.509E-06 | 4.73E-10 | 9.252E-12 | 1.432E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.093 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 55.376 | mm | 0.222 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 82.06 | mm | 0.328 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
