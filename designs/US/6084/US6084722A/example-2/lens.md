# Zoom lens, 13 elements, 1 to 16.18 mm, f/1.65 to 2.48

- lens: US6084722A/example-2
- source: US6084722A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.18
- f_number: 1.65 to 2.48
- half_field_deg: 27.95 to 1.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type and image pickup
apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 16.18 mm at f/1.65
to 2.48, with a half field of 27.95 to 1.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.17 | 8.24 | 4.19 | 0.71 | 0.382675 |
| 2 | 7.6 | not given | not given | 6.84 | 1.56 | 3.3 | 1.6 | 0.382831 |
| 3 | 16.18 | 2.48 | 1.9 | 8.12 | 0.29 | 4.24 | 0.66 | 0.371736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.325 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 7.891 | 0.99 | 1.603112 / 60.7 | element 2 |
| 3 | -364.883 | 0.04 | air |  |
| 4 | 7.64 | 0.6 | 1.696797 / 55.5 | element 3 |
| 5 | 19.962 | d5 | air |  |
| 6 | 10.172 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.659 | 0.51 | air |  |
| 8 | 159.532 | 0.16 | 1.622992 / 58.1 | element 5 |
| 9 | 8.368 | 0.28 | air |  |
| 10 | -3.413 | 0.16 | 1.712995 / 53.8 | element 6 |
| 11 | 24.978 | 0.09 | air |  |
| 12 | 5.332 | 0.41 | 1.84666 / 23.8 | element 7 |
| 13 | -9.698 | d13 | air |  |
| 14 | infinity | 0.57 | air | stop |
| 15 | -5.622 | 0.14 | 1.804 / 46.6 | element 8 |
| 16 | 6.173 | 0.32 | 1.698947 / 30.1 | element 9 |
| 17 | 22.112 | 0.13 | air |  |
| 18 | 6.412 | 0.85 | 1.583126 / 59.4 | element 10, asphere |
| 19 | -4.253 | d19 | air |  |
| 20 | 7.033 | 0.51 | 1.583126 / 59.4 | element 11, asphere |
| 21 | -38.453 | 0.03 | air |  |
| 22 | 5.098 | 0.18 | 1.84666 / 23.8 | element 12 |
| 23 | 2.847 | 0.96 | 1.48749 / 70.2 | element 13 |
| 24 | -8.306 | d24 | air |  |
| 25 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 26 | infinity | 0.71 | air |  |
| 27 | infinity | 0.24 | 1.55 / 60 |  |
| 28 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 29 | infinity | 0.43 | 1.52 / 64 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0.00250194 | -4.6583E-03 | 1.70516E-04 | -1.24257E-05 | 1.06869E-06 |
| 20 | 7.55051 | -3.42569E-03 | -3.05E-04 | 2.08802E-05 | -1.47323E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.18 | mm | 0.0647 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
