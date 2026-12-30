# Zoom lens, 9 elements, 5.95 to 21.15 mm, f/2.88 to 5.5

- lens: US6989943B2/example-4
- source: US6989943B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 21.15
- f_number: 2.88 to 5.5
- half_field_deg: 37.4 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having zoom lens system". It has 9 elements and 2 aspheric surfaces. The focal length is 5.95 to
21.15 mm at f/2.88 to 5.5, with a half field of 37.4 to 12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.88 | 37.4 | 26.23 | 4.44 | 1.395946 |
| 2 | 13.55 | not given | not given | 7.43 | 13.47 | 1.401199 |
| 3 | 21.15 | 5.5 | 12.15 | 2.15 | 22.51 | 1.378953 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.355 | 1.7 | 1.80238 / 40.8 | element 1 |
| 2 | 9.772 | 2.04 | air | asphere |
| 3 | 30.308 | 1 | 1.834807 / 42.7 | element 2 |
| 4 | 9.097 | 2.27 | air |  |
| 5 | 13.305 | 2.7 | 1.84666 / 23.9 | element 3 |
| 6 | 60.923 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 9.092 | 2.3 | 1.583126 / 59.4 | element 4 |
| 9 | -208.866 | 1.13 | air |  |
| 10 | 10.586 | 3.19 | 1.72727 / 40.6 | element 5, asphere |
| 11 | -9.612 | 0.7 | 1.72825 / 28.5 | element 6 |
| 12 | 5.959 | 4.24 | air |  |
| 13 | 17.117 | 0.6 | 1.772499 / 49.6 | element 7 |
| 14 | 11.001 | 2.03 | 1.48749 / 70.2 | element 8 |
| 15 | -48.018 | d15 | air |  |
| 16 | 22.166 | 1.65 | 1.581439 / 40.8 | element 9 |
| 17 | -1220.307 | 1 | air |  |
| 18 | infinity | 2.4 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.08887 | 1.80057E-05 | -1.43826E-06 | 1.46413E-08 | -1.52379E-10 |
| 10 | -0.884982 | -8.76118E-05 | -6.35206E-06 | 3.80462E-07 | -1.89851E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.55 | mm | 0.0542 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.15 | mm | 0.0846 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A4 (B) of surface 2 is printed as -1.80057e-05. With +1.80057e-05 the light at
  0.8 of the half field meets within 4 micrometers (rms) at the wide end and 3 at the long end; as
  printed it is 33 and 9.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
