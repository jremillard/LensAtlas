# Zoom lens, 17 elements, 82 to 390 mm, f/4.61 to 5.73

- lens: US6141156A/example-2
- source: US6141156A
- example: Working Example 2, Table 2A in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 390
- f_number: 4.61 to 5.73
- half_field_deg: 15.33 to 3.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Antivibration zoom lens". It has 17 elements with
spherical surfaces only. The focal length is 82 to 390 mm at f/4.61 to 5.73, with a half field of
15.33 to 3.08 degrees. The table gives 3 positions.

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
| 1 | 82 | 4.609 | 15.33 | 8.15314 | 26.53641 | 5.17532 | 37.32014 | 27.02506 | 41.291005 |
| 2 | 200 | not given | not given | 43.69737 | 14.62007 | 17.09165 | 28.46874 | 16.43257 | 60.735046 |
| 3 | 390 | 5.733 | 3.075 | 60.26527 | 3.21361 | 28.49811 | 32.28053 | 1.12113 | 72.235052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.82 | 3.7 | 1.805182 / 25.41 | element 1 |
| 2 | 80.1823 | 11 | 1.49782 / 82.52 | element 2 |
| 3 | -1906.3761 | 0.2 | air |  |
| 4 | 115.5621 | 7.3 | 1.49782 / 82.52 | element 3 |
| 5 | -1153.4648 | d5 | air |  |
| 6 | -436.3402 | 3.9 | 1.805182 / 25.41 | element 4 |
| 7 | -55.7552 | 1.8 | 1.796681 / 45.37 | element 5 |
| 8 | 147.3405 | 3.995 | air |  |
| 9 | -117.2946 | 1.7 | 1.64 / 60.03 | element 6 |
| 10 | 38.7302 | 3.7 | 1.80384 / 33.89 | element 7 |
| 11 | 97.3804 | 5.6009 | air |  |
| 12 | -72.4513 | 2 | 1.796681 / 45.37 | element 8 |
| 13 | -196.7135 | d13 | air |  |
| 14 | 86.244 | 4.7 | 1.48749 / 70.41 | element 9 |
| 15 | -172.9919 | 0.2 | air |  |
| 16 | 81.6223 | 5.5 | 1.48749 / 70.41 | element 10 |
| 17 | -58.9591 | 2 | 1.79631 / 40.9 | element 11 |
| 18 | -92.5276 | d18 | air |  |
| 19 | -55.9302 | 1.5 | 1.5168 / 64.1 | element 12 |
| 20 | -957.9031 | d20 | air |  |
| 21 | 122.1647 | 5.4 | 1.48749 / 70.41 | element 13 |
| 22 | -30.9644 | 2 | 1.805182 / 25.41 | element 14 |
| 23 | -54.5251 | 0.2 | air |  |
| 24 | 64.9078 | 3.5 | 1.5168 / 64.1 | element 15 |
| 25 | -163.7957 | d25 | air |  |
| 26 | -76.7651 | 1.5 | 1.796681 / 45.37 | element 16 |
| 27 | 25.8257 | 4 | 1.805182 / 25.41 | element 17 |
| 28 | 74.7821 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.29099 | mm | 0.165 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.73491 | mm | 0.243 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.23459 | mm | 0.289 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the third and the fourth lens group, in the space
  behind surface 18. Its place is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
