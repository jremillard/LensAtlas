# Zoom lens, 14 elements, 76.61 to 290.12 mm, f/4.27 to 5.85

- lens: US7304805B2/example-5
- source: US7304805B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.61 to 290.12
- f_number: 4.27 to 5.85
- half_field_deg: 15.75 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 14 elements and one aspheric surface. The focal length is 76.61 to
290.12 mm at f/4.27 to 5.85, with a half field of 15.75 to 4.25 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.61 | 4.27 | 15.75 | 7.64 | 33.01 | 0.76 | 21.16 | 39.127833 |
| 2 | not given | not given | not given | 36.6 | 18.22 | 15.55 | 15.53 | 44.744237 |
| 3 | 290.12 | 5.85 | 4.25 | 62.65 | -0.16 | 33.93 | -0.54 | 60.835405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.523 | 0.5 | 1.784723 / 25.7 | element 1 |
| 2 | 62.741 | 6.16 | 1.51633 / 64.2 | element 2 |
| 3 | 1157.754 | 0.2 | air |  |
| 4 | 78.102 | 4.5 | 1.51633 / 64.2 | element 3 |
| 5 | 321.409 | 2.19 | 1.63555 / 22.7 | element 4 |
| 6 | 1098.172 | d6 | air | asphere |
| 7 | -174.22 | 3.64 | 1.834807 / 42.7 | element 5 |
| 8 | 27.885 | 6.49 | air |  |
| 9 | 40.553 | 4.38 | 1.846659 / 23.8 | element 6 |
| 10 | 192.559 | d10 | air |  |
| 11 | infinity | 10.19 | air | stop |
| 12 | -257.189 | 2.2 | 1.805181 / 25.4 | element 7 |
| 13 | 102.408 | 4.11 | 1.517417 / 52.4 | element 8 |
| 14 | -35.099 | d14 | air |  |
| 15 | 89.06 | 4.32 | 1.48749 / 70.2 | element 9 |
| 16 | -28.697 | 1.62 | 1.834 / 37.2 | element 10 |
| 17 | -121.29 | 0.47 | air |  |
| 18 | 56.215 | 3.99 | 1.571351 / 53 | element 11 |
| 19 | -79.475 | d19 | air |  |
| 20 | 1487.422 | 2.37 | 1.743198 / 49.3 | element 12 |
| 21 | 34.244 | 2.41 | air |  |
| 22 | -103.195 | 1.39 | 1.712995 / 53.8 | element 13 |
| 23 | 38.205 | 2.2 | 1.728249 / 28.5 | element 14 |
| 24 | -1721.772 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | -4.84997E-09 | -3.68157E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.61 | mm | 0.306 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 290.12 | mm | 1.16 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- The patent prints 149.09 mm for position 2, the geometric mean of the two ends. The printed spaces
  give 133.8 mm, with the lens in focus, so 149.09 is not the focal length at these spaces.
