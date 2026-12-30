# Zoom lens, 17 elements, 28.8 to 146 mm, f/4.1 to 5.7

- lens: US4963006A/table-4
- source: US4963006A
- example: Table 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 28.8 to 146
- f_number: 4.1 to 5.7
- half_field_deg: 38.3 to 8.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with inner or rear focusing system". It
has 17 elements with spherical surfaces only. The focal length is 28.8 to 146 mm at f/4.1 to 5.7,
with a half field of 38.3 to 8.25 degrees. The table gives 6 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 38.3 | 0.7417 | 23.4631 | 1.9772 | 12.1598 | 39.918578 |
| 2 | 35 | not given | not given | 4.8413 | 19.4813 | 3.1084 | 10.3333 | 43.510341 |
| 3 | 50 | not given | not given | 12.4422 | 13.6422 | 5.5748 | 7.3395 | 49.909365 |
| 4 | 70 | not given | not given | 19.2972 | 9.3221 | 7.6181 | 5.2374 | 57.317746 |
| 5 | 105 | not given | not given | 25.9537 | 4.8258 | 10.2655 | 3.368 | 69.012487 |
| 6 | 146 | 5.7 | 8.25 | 29.1036 | 1.6972 | 12.0567 | 2.0924 | 85.751206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.846 | 1.9 | 1.86074 / 23 | element 1 |
| 2 | 64.913 | 7.9 | 1.6172 / 54 | element 2 |
| 3 | -966.969 | 0.1 | air |  |
| 4 | 48.137 | 5.4 | 1.72 / 50.3 | element 3 |
| 5 | 160.443 | d5 | air |  |
| 6 | 53.009 | 1.2 | 1.78797 / 47.5 | element 4 |
| 7 | 16.902 | 7.8 | air |  |
| 8 | -67.538 | 1.1 | 1.78797 / 47.5 | element 5 |
| 9 | 28.182 | 2.3 | 1.86074 / 23 | element 6 |
| 10 | 51.522 | 2.3 | air |  |
| 11 | 31.688 | 4 | 1.78472 / 25.8 | element 7 |
| 12 | -80.446 | 1 | air |  |
| 13 | -39.394 | 1 | 1.77279 / 49.4 | element 8 |
| 14 | 73.669 | d14 | air |  |
| 15 | 121.643 | 3.6 | 1.48749 / 70.2 | element 9 |
| 16 | -61.082 | 0.1 | air |  |
| 17 | 58.219 | 4 | 1.48749 / 70.2 | element 10 |
| 18 | -244.932 | 2.2 | air |  |
| 19 | 30.508 | 1.3 | 1.80458 / 25.5 | element 11 |
| 20 | 16.141 | 8 | 1.6228 / 57 | element 12 |
| 21 | -213.435 | d21 | air |  |
| 22 | -66.796 | 1.2 | 1.79668 / 45.4 | element 13 |
| 23 | 30.075 | 1.2 | air |  |
| 24 | 30.186 | 2.8 | 1.86074 / 23 | element 14 |
| 25 | 56.097 | d25 | air |  |
| 26 | 178.339 | 6.8 | 1.48749 / 70.2 | element 15 |
| 27 | -24.41 | 0.1 | air |  |
| 28 | 47.492 | 4.8 | 1.5168 / 64.1 | element 16 |
| 29 | -65.021 | 2.2 | air |  |
| 30 | -26.793 | 2 | 1.90265 / 35.8 | element 17 |
| 31 | -233.439 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.8 | mm | 0.115 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7417 | mm | 0.0175 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | lens table of Table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.4631 | mm | 0.0939 | printed | lens table of Table 4 in text.md |
| f_4 | focal length | position 4 | 70 | mm | 0.28 | printed | lens table of Table 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 1.9772 | mm | 0.035 | printed | lens table of Table 4 in text.md |
| f_5 | focal length | position 5 | 105 | mm | 0.42 | printed | lens table of Table 4 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 12.1598 | mm | 0.0525 | printed | lens table of Table 4 in text.md |
| f_6 | focal length | position 6 | 146 | mm | 0.584 | printed | lens table of Table 4 in text.md |
| bf_6 | paraxial focus from the last surface of the table | position 6 | 39.9197 | mm | 0.16 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 39.9186),
  `bf_2` (calculated 43.5103), `bf_3` (calculated 49.9094), `bf_4` (calculated 57.3177), `bf_5`
  (calculated 69.0125), `bf_6` (calculated 85.7512). The patent means something else, or the number
  was misread.
