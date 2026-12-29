# Zoom lens, 13 elements, 71.4 to 292 mm, f/4.09 to 5.53

- lens: US5838499A/table-3
- source: US5838499A
- example: Table 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 71.4 to 292
- f_number: 4.09 to 5.53
- half_field_deg: 0.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 71.4 to 292 mm at f/4.09 to 5.53, with a half
field of 0.88 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.09 | 0.876 | 2.24237 | 4.04337 | 51.06705 | 24.86161 | 40.272003 |
| 2 | 92 | not given | not given | 10.6115 | 8.38006 | 40.6127 | 22.61014 | 49.450287 |
| 3 | 150 | not given | not given | 30.06716 | 14.08602 | 19.3595 | 18.70172 | 64.460951 |
| 4 | 247 | not given | not given | 58.68274 | 12.52721 | 2.77583 | 8.22863 | 82.184729 |
| 5 | 292 | 5.53 | not given | 70.04168 | 6.79451 | 3.38298 | 1.99522 | 95.475184 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.981 | 2.2 | 1.80384 / 33.89 | element 1 |
| 2 | 93.5518 | 6.8 | 1.49782 / 82.52 | element 2 |
| 3 | -530.0147 | 0.4 | air |  |
| 4 | 92.1085 | 5.8 | 1.5168 / 64.1 | element 3 |
| 5 | 17809.6242 | d5 | air |  |
| 6 | -158.2396 | 1.7 | 1.79631 / 40.9 | element 4 |
| 7 | 48.1972 | 2 | air |  |
| 8 | 36.7162 | 4.6 | 1.68893 / 31.08 | element 5 |
| 9 | 185.3984 | d9 | air |  |
| 10 | -58.8727 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 53.2911 | 1.6 | air |  |
| 12 | 70.3233 | 4.4 | 1.69911 / 27.83 | element 7 |
| 13 | -91.1089 | d13 | air |  |
| 14 | 74.4018 | 2 | 1.804581 / 25.5 | element 8 |
| 15 | 39.7363 | 6.2 | 1.51835 / 60.23 | element 9 |
| 16 | -72.1866 | 0.2 | air |  |
| 17 | 50.8262 | 6 | 1.56384 / 60.69 | element 10 |
| 18 | -48.0039 | 1.5 | 1.80384 / 33.89 | element 11 |
| 19 | -151.9661 | d19 | air |  |
| 20 | 207.9123 | 3 | 1.69911 / 27.83 | element 12 |
| 21 | -74.4884 | 3.8 | air |  |
| 22 | -69.1994 | 1.5 | 1.772789 / 49.45 | element 13 |
| 23 | 32.9665 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.2718 | mm | 0.161 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 92 | mm | 0.368 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.45001 | mm | 0.198 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.46054 | mm | 0.258 | printed | lens table of Table 3 in text.md |
| f_4 | focal length | position 4 | 247 | mm | 0.988 | printed | lens table of Table 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 82.18415 | mm | 0.329 | printed | lens table of Table 3 in text.md |
| f_5 | focal length | position 5 | 292 | mm | 1.17 | printed | lens table of Table 3 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 95.47448 | mm | 0.382 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
