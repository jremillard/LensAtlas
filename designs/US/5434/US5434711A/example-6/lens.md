# Zoom lens, 5 elements, 39.18 to 102 mm, f/4 to 8.3

- lens: US5434711A/example-6
- source: US5434711A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.18 to 102
- f_number: 4 to 8.3
- half_field_deg: 29.4 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 5 aspheric surfaces. The focal length is 39.18 to 102 mm at f/4 to 8.3, with a half
field of 29.4 to 11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 39.18 | 4 | 29.4 | 6.02 | 19.47 | 9.814688 |
| 2 | 70 | 6 | 17 | 14.61 | 10.86 | 31.985692 |
| 3 | 102 | 8.3 | 11.9 | 18.67 | 6.8 | 54.139185 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.351 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 85.274 | 1.68 | air |  |
| 3 | 20.648 | 6 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -111.98 | d4 | air |  |
| 5 | -18.874 | 1.5 | 1.801 / 35 | element 3, asphere |
| 6 | -58.058 | 5.5 | 1.65844 / 50.9 | element 4 |
| 7 | -11.42 | d7 | air | asphere |
| 8 | -18.548 | 1.5 | 1.72916 / 54.7 | element 5 |
| 9 | -1921.916 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -7.11362E-06 | -9.03742E-09 | 8.08607E-11 |
| 3 | 0 | -1.43103E-07 | 5.65142E-09 | -1.55623E-10 |
| 5 | 0 | -1.79668E-04 | -3.83094E-07 | -4.81017E-08 |
| 7 | 0 | -3.764E-05 | 4.51396E-08 | -4.16492E-09 |
| 9 | 0 | -1.68616E-05 | -9.00082E-09 | 3.641E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.18 | mm | 0.157 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.82 | mm | 0.0393 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.9 | mm | 0.128 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54 | mm | 0.216 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints d7 = 9.86 and 5.80 for the second and third position. Both are 1.00 too small,
  and d4 = 16.61 and 20.67 are 2.00 too large: with the values here the printed focal lengths and
  back focus follow, and the first and third lens group stay at the same distance, as at the first
  position. With the printed values the focal lengths come out 8 to 25 percent too long. Examples 4
  to 9 of the patent have the same mistake.
