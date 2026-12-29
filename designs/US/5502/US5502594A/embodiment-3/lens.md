# Zoom lens, 13 elements, 76.499 to 292 mm, f/4.62 to 5.77

- lens: US5502594A/embodiment-3
- source: US5502594A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.499 to 292
- f_number: 4.62 to 5.77
- half_field_deg: 16.3 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens incorporating vibration-proofing
function". It has 13 elements with spherical surfaces only. The focal length is 76.499 to 292 mm at
f/4.62 to 5.77, with a half field of 16.3 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.4987 | 4.62 | 16.3 | 2.0535 | 4.1341 | 55.3562 | 30.1656 | 41.51727 |
| 2 | 150 | not given | not given | 25.9285 | 20.1309 | 23.7336 | 21.9163 | 65.39144 |
| 3 | 291.9999 | 5.77 | 4.1 | 61.43 | 20.1276 | 9.2402 | 0.9115 | 100.8907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 280.061 | 2 | 1.79631 / 40.9 | element 1 |
| 2 | 77.586 | 7.3 | 1.49782 / 82.6 | element 2 |
| 3 | -428.027 | 0.2 | air |  |
| 4 | 87.627 | 6.5 | 1.5186 / 70.1 | element 3 |
| 5 | -427.957 | d5 | air |  |
| 6 | -142.978 | 1.7 | 1.54814 / 45.9 | element 4 |
| 7 | 22.745 | 5.5 | 1.62004 / 36.3 | element 5 |
| 8 | 104.648 | d8 | air |  |
| 9 | -52.404 | 1.5 | 1.78797 / 47.5 | element 6 |
| 10 | 56.961 | 3.6 | 1.64831 / 33.8 | element 7 |
| 11 | -75.627 | d11 | air |  |
| 12 | 152.933 | 3.8 | 1.717 / 48.1 | element 8 |
| 13 | -43.246 | 1.6 | 1.86074 / 23 | element 9 |
| 14 | -83.641 | 0.5 | air |  |
| 15 | 71.466 | 4.5 | 1.6228 / 57 | element 10 |
| 16 | -42.561 | 1.6 | 1.80384 / 33.9 | element 11 |
| 17 | -150.924 | d17 | air |  |
| 18 | 156.427 | 3.7 | 1.80384 / 33.9 | element 12 |
| 19 | -36.315 | 1.5 | 1.77279 / 49.4 | element 13 |
| 20 | 33.124 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.4987 | mm | 0.306 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 291.9999 | mm | 1.17 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.518 | mm | 0.166 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.3932 | mm | 0.262 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 100.8948 | mm | 0.404 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text puts it in the fourth lens group, in front of the first lens of that group It does
  not say at what distance, so surface 12 next to it is used.
