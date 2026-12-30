# Zoom lens, 16 elements, 82 to 390 mm, f/4.6 to 5.72

- lens: US6141156A/example-5
- source: US6141156A
- example: Working Example 5, Table 5A in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 390
- f_number: 4.6 to 5.72
- half_field_deg: 15.37 to 3.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Antivibration zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 82 to 390 mm at f/4.6 to 5.72, with a half field of
15.37 to 3.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d19 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82 | 4.601 | 15.365 | 3.81635 | 29.713 | 9.09357 | 32.78273 | 26.87093 | 41.182766 |
| 2 | 200 | not given | not given | 43.90264 | 15.75413 | 23.05245 | 22.30105 | 18.00315 | 60.532285 |
| 3 | 390 | 5.718 | 3.07 | 62.91385 | 3.13367 | 35.67291 | 28.96372 | 2.57985 | 69.293116 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.3536 | 3.6 | 1.805182 / 25.41 | element 1 |
| 2 | 77.5348 | 11.5 | 1.49782 / 82.52 | element 2 |
| 3 | -649.6334 | 0.2 | air |  |
| 4 | 139.0226 | 5.7 | 1.49782 / 82.52 | element 3 |
| 5 | -3395.8712 | d5 | air |  |
| 6 | -235.9202 | 1.5 | 1.64 / 60.03 | element 4 |
| 7 | 150.2688 | 4.5405 | air |  |
| 8 | -106.9616 | 1.5 | 1.64 / 60.03 | element 5 |
| 9 | 39.8871 | 4 | 1.805182 / 25.41 | element 6 |
| 10 | 105.5047 | 5.9488 | air |  |
| 11 | -88.6768 | 1.5 | 1.64 / 60.03 | element 7 |
| 12 | 1433.0844 | d12 | air |  |
| 13 | 66.3747 | 4.5 | 1.5168 / 64.1 | element 8 |
| 14 | -243.4845 | 0.2 | air |  |
| 15 | 78.0076 | 5.1 | 1.5168 / 64.1 | element 9 |
| 16 | -134.8971 | 1.7 | 1.80384 / 33.89 | element 10 |
| 17 | -921.5024 | d17 | air |  |
| 18 | -41.7773 | 2.5 | 1.5168 / 64.1 | element 11 |
| 19 | -55.4641 | d19 | air |  |
| 20 | 80.3432 | 1.5 | 1.805182 / 25.41 | element 12 |
| 21 | 34.4733 | 4.9 | 1.5168 / 64.1 | element 13 |
| 22 | -171.7238 | 0.2 | air |  |
| 23 | 43.3358 | 2.8 | 1.5168 / 64.1 | element 14 |
| 24 | 1575.7021 | d24 | air |  |
| 25 | -72.9581 | 1.5 | 1.796681 / 45.37 | element 15 |
| 26 | 24.4201 | 3.8 | 1.805182 / 25.41 | element 16 |
| 27 | 88.3466 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Example 1 lens table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.1828 | mm | 0.165 | printed | lens table of Example 1 lens table 5 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 1 lens table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.53225 | mm | 0.242 | printed | lens table of Example 1 lens table 5 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Example 1 lens table 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.29282 | mm | 0.277 | printed | lens table of Example 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the third and the fourth lens group, in the space
  behind surface 17. Its place is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
