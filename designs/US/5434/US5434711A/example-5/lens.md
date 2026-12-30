# Zoom lens, 4 elements, 39.18 to 102 mm, f/4 to 8.3

- lens: US5434711A/example-5
- source: US5434711A
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.18 to 102
- f_number: 4 to 8.3
- half_field_deg: 29.2 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 4
elements and 6 aspheric surfaces. The focal length is 39.18 to 102 mm at f/4 to 8.3, with a half
field of 29.2 to 11.95 degrees. The table gives 3 positions.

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
| 1 | 39.18 | 4 | 29.2 | 4.02 | 13.85 | 12.867893 |
| 2 | 70 | 6 | 17.1 | 10.25 | 7.6 | 35.022644 |
| 3 | 102 | 8.3 | 11.95 | 13.16 | 4.69 | 57.482868 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.249 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 83.053 | 0.75 | air | asphere |
| 3 | 15.237 | 4.62 | 1.48749 / 70.2 | element 2 |
| 4 | -2524.754 | d4 | air |  |
| 5 | -16.153 | 6.4 | 1.56907 / 71.3 | element 3, asphere |
| 6 | -9.702 | d6 | air | asphere |
| 7 | -11.909 | 1.5 | 1.72916 / 54.7 | element 4, asphere |
| 8 | -55.343 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.37615E-06 | -5.77215E-08 | 1.00246E-09 |
| 2 | 0 | 1.06053E-05 | -8.82891E-08 | 1.51502E-09 |
| 5 | 0 | -2.64782E-04 | -2.2831E-06 | -2.0533E-08 |
| 6 | 0 | -9.85591E-06 | 1.40264E-07 | 1.13491E-08 |
| 7 | 0 | 8.35198E-05 | 8.6179E-07 | -6.86891E-09 |
| 8 | 0 | 2.1277E-05 | -5.59959E-08 | -7.65894E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.18 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.86 | mm | 0.0514 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35 | mm | 0.14 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.4 | mm | 0.23 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints d6 = 6.60 and 3.69 for the second and third position. Both are 1.00 too small:
  with the values here the printed focal lengths and back focus follow, and the first and third lens
  group stay at the same distance, as at the first position. With the printed values the focal
  lengths come out 8 to 25 percent too long. Examples 4 to 9 of the patent have the same mistake.
