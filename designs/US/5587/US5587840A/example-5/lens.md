# Zoom lens, 6 elements, 31.1 to 89.16 mm, f/3.91 to 8.87

- lens: US5587840A/example-5
- source: US5587840A
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.1 to 89.16
- f_number: 3.91 to 8.87
- half_field_deg: 34.85 to 13.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 2 aspheric
surfaces. The focal length is 31.1 to 89.16 mm at f/3.91 to 8.87, with a half field of 34.85 to
13.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d6 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 31.1 | 3.91 | 34.85 | 0.85 | 2.97 | 11.18 | 7.470447 |
| 2 | 59.87 | not given | not given | 7.95 | 9.93 | 4.23 | 28.669114 |
| 3 | 89.16 | 8.87 | 13.65 | 14.17 | 12.88 | 1.28 | 49.922836 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.172 | 3.87 | 1.51633 / 64.2 | element 1 |
| 2 | -56.626 | 0.15 | air |  |
| 3 | -51.758 | 1.5 | 1.805181 / 25.4 | element 2 |
| 4 | -1251.512 | d4 | air |  |
| 5 | 13.351 | 3.47 | 1.621021 / 35.3 | element 3 |
| 6 | 20.288 | d6 | air |  |
| 7 | infinity | 2.65 | air | stop |
| 8 | -8.978 | 1.25 | 1.805181 / 25.4 | element 4 |
| 9 | -12.6 | 0.7 | air |  |
| 10 | 56.478 | 4.71 | 1.583126 / 59.4 | element 5 |
| 11 | -12.206 | d11 | air | asphere |
| 12 | -12.63 | 2.51 | 1.6779 / 55.3 | element 6, asphere |
| 13 | -180.398 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 1.0266E-04 | -2.28136E-07 | 2.60121E-08 | -2.72152E-10 |
| 12 | -0.493741 | 5.5037E-05 | 4.3806E-07 | -4.16066E-09 | 1.24369E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.1 | mm | 0.124 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 59.87 | mm | 0.239 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 89.16 | mm | 0.357 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: with these terms the image on the axis stays less sharp than in the other examples. One
  of them may be a misprint.
- K of surface 12: the patent prints -49.3741. With that number rays don't focus. With -0.493741
  they do, at all positions, so the printed number is a misprint and -0.493741 is used.
