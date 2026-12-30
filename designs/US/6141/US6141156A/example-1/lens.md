# Zoom lens, 17 elements, 82 to 390 mm, f/4.6 to 5.7

- lens: US6141156A/example-1
- source: US6141156A
- example: Working Example 1, Table 1A in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 390
- f_number: 4.6 to 5.7
- half_field_deg: 15.33 to 3.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Antivibration zoom lens". It has 17 elements with
spherical surfaces only. The focal length is 82 to 390 mm at f/4.6 to 5.7, with a half field of
15.33 to 3.07 degrees. The table gives 3 positions.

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
| 1 | 82 | 4.602 | 15.33 | 7.42382 | 28.17593 | 4.1217 | 37.61504 | 26.90151 | 41.256673 |
| 2 | 200 | not given | not given | 42.78673 | 16.35257 | 15.94507 | 28.65559 | 16.53637 | 60.581432 |
| 3 | 390 | 5.699 | 3.07 | 59.35655 | 5.00406 | 27.29358 | 32.2222 | 1.46427 | 72.087272 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.7716 | 3.7 | 1.805182 / 25.41 | element 1 |
| 2 | 79.9886 | 11 | 1.49782 / 82.52 | element 2 |
| 3 | -2055.6763 | 0.2 | air |  |
| 4 | 117.9785 | 7.3 | 1.49782 / 82.52 | element 3 |
| 5 | -906.2409 | d5 | air |  |
| 6 | -15577.166 | 3.9 | 1.805182 / 25.41 | element 4 |
| 7 | -57.2071 | 1.8 | 1.79631 / 40.9 | element 5 |
| 8 | 168.8912 | 4.5736 | air |  |
| 9 | -95.0141 | 1.7 | 1.64 / 60.03 | element 6 |
| 10 | 32.045 | 4.1 | 1.80384 / 33.89 | element 7 |
| 11 | 74.4412 | 4.9512 | air |  |
| 12 | -115.6889 | 2 | 1.796681 / 45.37 | element 8 |
| 13 | 79135.948 | d13 | air |  |
| 14 | 62.8733 | 4.7 | 1.48749 / 70.41 | element 9 |
| 15 | -182.4992 | 0.2 | air |  |
| 16 | 80.697 | 5.5 | 1.48749 / 70.41 | element 10 |
| 17 | -56.1366 | 2 | 1.79631 / 40.9 | element 11 |
| 18 | -117.6956 | d18 | air |  |
| 19 | -62.7055 | 1.5 | 1.5168 / 64.1 | element 12 |
| 20 | 1147.714 | d20 | air |  |
| 21 | 134.394 | 5.4 | 1.48749 / 70.41 | element 13 |
| 22 | -30.0602 | 2 | 1.805182 / 25.41 | element 14 |
| 23 | -50.0206 | 0.2 | air |  |
| 24 | 53.5997 | 3.5 | 1.5168 / 64.1 | element 15 |
| 25 | -602.0424 | d25 | air |  |
| 26 | -75.0368 | 1.5 | 1.796681 / 45.37 | element 16 |
| 27 | 25.843 | 4 | 1.805182 / 25.41 | element 17 |
| 28 | 76.4832 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Lens table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.25649 | mm | 0.165 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Lens table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.58108 | mm | 0.242 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Lens table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.0866 | mm | 0.288 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the third and the fourth lens group, in the space
  behind surface 18. Its place is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
