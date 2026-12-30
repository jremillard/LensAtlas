# Zoom lens, 4 elements, 39.18 to 102 mm, f/4 to 8.3

- lens: US5434711A/example-4
- source: US5434711A
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.18 to 102
- f_number: 4 to 8.3
- half_field_deg: 29.5 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 4
elements and 5 aspheric surfaces. The focal length is 39.18 to 102 mm at f/4 to 8.3, with a half
field of 29.5 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 39.18 | 4 | 29.5 | 4.02 | 19.37 | 9.0302 |
| 2 | 70.5 | 6 | 17.1 | 13.06 | 10.31 | 30.330587 |
| 3 | 102 | 8.3 | 12 | 17.32 | 6.05 | 50.940819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -909.905 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 36.538 | 2.57 | air |  |
| 3 | 19.265 | 6.42 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -63.275 | d4 | air |  |
| 5 | -23.95 | 7 | 1.56907 / 71.3 | element 3, asphere |
| 6 | -13.365 | d6 | air | asphere |
| 7 | -13.993 | 1.5 | 1.72916 / 54.7 | element 4 |
| 8 | -66.591 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.07136E-05 | 6.55687E-08 | -5.89862E-11 |
| 3 | 0 | 2.06256E-05 | -1.07901E-07 | 0 |
| 5 | 0 | -1.47086E-04 | 5.09211E-07 | -4.48661E-08 |
| 6 | 0 | -4.11337E-05 | 3.37492E-07 | -9.34828E-09 |
| 8 | 0 | -2.90114E-05 | 6.78345E-08 | -2.80831E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.18 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 70.5 | mm | 0.282 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.03 | mm | 0.0361 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.3 | mm | 0.121 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.9 | mm | 0.204 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints d6 = 9.31 and 5.05 for the second and third position. Both are 1.00 too small:
  with the values here the printed focal lengths and back focus follow, and the first and third lens
  group stay at the same distance, as at the first position. With the printed values the focal
  lengths come out 8 to 25 percent too long. Examples 4 to 9 of the patent have the same mistake.
