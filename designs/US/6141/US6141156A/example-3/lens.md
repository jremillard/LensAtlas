# Zoom lens, 17 elements, 82 to 390 mm, f/4.6 to 5.71

- lens: US6141156A/example-3
- source: US6141156A
- example: Working Example 3, Table 3A in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 390
- f_number: 4.6 to 5.71
- half_field_deg: 15.31 to 3.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Antivibration zoom lens". It has 17 elements with
spherical surfaces only. The focal length is 82 to 390 mm at f/4.6 to 5.71, with a half field of
15.31 to 3.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d20 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82 | 4.604 | 15.31 | 3.55769 | 29.77245 | 5.38839 | 35.8148 | 26.94979 | 40.961325 |
| 2 | 200 | not given | not given | 42.06526 | 16.29086 | 18.86999 | 23.98529 | 17.40487 | 62.335506 |
| 3 | 390 | 5.706 | 3.075 | 60.99685 | 3.46892 | 31.69193 | 30.39364 | 2.21634 | 71.11498 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.6051 | 3.7 | 1.805182 / 25.41 | element 1 |
| 2 | 77.6888 | 11.8 | 1.49782 / 82.52 | element 2 |
| 3 | -478.2821 | 0.2 | air |  |
| 4 | 136.6895 | 5.9 | 1.49782 / 82.52 | element 3 |
| 5 | 3925.6664 | d5 | air |  |
| 6 | -249.6323 | 3.5 | 1.805182 / 25.41 | element 4 |
| 7 | -56.1648 | 1.8 | 1.796681 / 45.37 | element 5 |
| 8 | 176.8033 | 3.8451 | air |  |
| 9 | -103.0599 | 1.7 | 1.64 / 60.03 | element 6 |
| 10 | 40.1106 | 3.7 | 1.80384 / 33.89 | element 7 |
| 11 | 109.4269 | 4.3226 | air |  |
| 12 | -164.2816 | 2 | 1.796681 / 45.37 | element 8 |
| 13 | 358.1137 | d13 | air |  |
| 14 | 69.1313 | 4.3 | 1.48749 / 70.41 | element 9 |
| 15 | -183.9573 | 0.2 | air |  |
| 16 | 60.8107 | 4.6 | 1.48749 / 70.41 | element 10 |
| 17 | -153.82 | 2 | 1.58144 / 40.76 | element 11 |
| 18 | 620.0448 | d18 | air |  |
| 19 | -57.5125 | 2.5 | 1.48749 / 70.41 | element 12 |
| 20 | -119.7637 | d20 | air |  |
| 21 | 135.7912 | 5.3 | 1.48749 / 70.41 | element 13 |
| 22 | -31.2472 | 1.5 | 1.805182 / 25.41 | element 14 |
| 23 | -57.4114 | 0.2 | air |  |
| 24 | 55.5339 | 3.2 | 1.48749 / 70.41 | element 15 |
| 25 | -924.8084 | d25 | air |  |
| 26 | -71.1892 | 1.5 | 1.796681 / 45.37 | element 16 |
| 27 | 24.9264 | 4.4 | 1.805182 / 25.41 | element 17 |
| 28 | 91.433 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.96151 | mm | 0.164 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.33595 | mm | 0.249 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.1161 | mm | 0.284 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the third and the fourth lens group, in the space
  behind surface 18. Its place is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
