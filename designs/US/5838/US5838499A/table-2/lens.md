# Zoom lens, 13 elements, 76.5 to 292 mm, f/4.32 to 5.53

- lens: US5838499A/table-2
- source: US5838499A
- example: Table 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 76.5 to 292
- f_number: 4.32 to 5.53
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 76.5 to 292 mm at f/4.32 to 5.53. The table gives
5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 4.32 | not given | 2.68087 | 3.11277 | 51.64913 | 25.002 | 43.127498 |
| 2 | 105 | not given | not given | 14.29144 | 8.21826 | 37.94691 | 21.98816 | 55.243776 |
| 3 | 150 | not given | not given | 30.56007 | 12.08029 | 20.92931 | 18.8751 | 65.953957 |
| 4 | 244 | not given | not given | 59.96616 | 10.42422 | 3.8473 | 8.20709 | 85.692842 |
| 5 | 292 | 5.53 | not given | 72.63954 | 4.33342 | 3.9815 | 1.49031 | 100.970405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1123.1244 | 1.8 | 1.80384 / 33.89 | element 1 |
| 2 | 97.4547 | 6.8 | 1.49782 / 82.52 | element 2 |
| 3 | -205.4845 | 0.4 | air |  |
| 4 | 86.0326 | 5.3 | 1.623741 / 47.1 | element 3 |
| 5 | 900.3396 | d5 | air |  |
| 6 | -127.9906 | 1.7 | 1.79631 / 40.9 | element 4 |
| 7 | 47.2914 | 2 | air |  |
| 8 | 36.5856 | 4.6 | 1.6727 / 32.17 | element 5 |
| 9 | 345.3175 | d9 | air |  |
| 10 | -65.2137 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 47.4724 | 1 | air |  |
| 12 | 58.2967 | 4.2 | 1.71736 / 29.46 | element 7 |
| 13 | -98.7143 | d13 | air |  |
| 14 | 69.1437 | 1.5 | 1.69895 / 30.04 | element 8 |
| 15 | 45.3348 | 5.4 | 1.5168 / 64.1 | element 9 |
| 16 | -60.3961 | 0.2 | air |  |
| 17 | 55.147 | 5.8 | 1.60311 / 60.64 | element 10 |
| 18 | -40.8274 | 1.4 | 1.80384 / 33.89 | element 11 |
| 19 | -2639.0837 | d19 | air |  |
| 20 | 375.9165 | 2.3 | 1.784702 / 26.05 | element 12 |
| 21 | -73.2724 | 3.8 | air |  |
| 22 | -63.9675 | 1.5 | 1.76684 / 46.8 | element 13 |
| 23 | 35.0298 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.12718 | mm | 0.173 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.24332 | mm | 0.221 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.95329 | mm | 0.264 | printed | lens table of Table 2 in text.md |
| f_4 | focal length | position 4 | 244 | mm | 0.976 | printed | lens table of Table 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 85.6919 | mm | 0.343 | printed | lens table of Table 2 in text.md |
| f_5 | focal length | position 5 | 292 | mm | 1.17 | printed | lens table of Table 2 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 100.96932 | mm | 0.404 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
