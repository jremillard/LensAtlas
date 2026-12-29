# Zoom lens, 15 elements, 28.93 to 101.46 mm, f/4.16 to 5.42

- lens: US6788464B2/example-3
- source: US6788464B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.93 to 101.46
- f_number: 4.16 to 5.42
- half_field_deg: 36.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 15 elements and one aspheric surface. The focal length is 28.93 to 101.46 mm at f/4.16
to 5.42, with a half field of 36.8 to 12.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.93 | 4.16 | 36.8 | 2.43 | 15.1 | 0.92 | 9.23 | 38.397876 |
| 2 | 49.59 | not given | not given | 9.76 | 7.5 | 4.41 | 5.74 | 52.185601 |
| 3 | 101.46 | 5.42 | 12.05 | 27.02 | 0.86 | 6.42 | 3.73 | 55.066279 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.986 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 62.807 | 6.75 | 1.622992 / 58.2 | element 2 |
| 3 | -687.901 | 0.2 | air |  |
| 4 | 40.254 | 5.38 | 1.712995 / 53.9 | element 3 |
| 5 | 113.21 | d5 | air |  |
| 6 | 120.661 | 1.2 | 1.834 / 37.2 | element 4 |
| 7 | 13.182 | 4.93 | air |  |
| 8 | -60.749 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 48.307 | 0.16 | air |  |
| 10 | 23.298 | 3.35 | 1.84666 / 23.8 | element 6 |
| 11 | -63.551 | 1.03 | air |  |
| 12 | -37.174 | 1 | 1.772499 / 49.6 | element 7 |
| 13 | 136.041 | d13 | air |  |
| 14 | infinity | 0.39 | air | stop |
| 15 | 26.22 | 1 | 1.84666 / 23.8 | element 8 |
| 16 | 13.48 | 4.09 | 1.603112 / 60.6 | element 9 |
| 17 | -49.033 | d17 | air |  |
| 18 | 26.427 | 2.8 | 1.749497 / 35.3 | element 10 |
| 19 | 50.82 | 2.34 | air |  |
| 20 | -45.974 | 2.47 | 1.805181 / 25.4 | element 11 |
| 21 | -13.593 | 1 | 1.72 / 42 | element 12 |
| 22 | 80.11 | d22 | air |  |
| 23 | 138.377 | 4 | 1.583126 / 59.4 | element 13 |
| 24 | -31.298 | 0.15 | air | asphere |
| 25 | 79.528 | 6.59 | 1.518229 / 58.9 | element 14 |
| 26 | -19.312 | 0.97 | air |  |
| 27 | -18.204 | 1.4 | 1.805181 / 25.4 | element 15 |
| 28 | -132.609 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | 0 | 7.03758E-06 | 6.37933E-09 | 7.45372E-11 | 3.19869E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.93 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 49.59 | mm | 0.198 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 101.46 | mm | 0.406 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
