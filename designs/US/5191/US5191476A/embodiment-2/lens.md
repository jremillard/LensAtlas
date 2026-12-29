# Zoom lens, 17 elements, 36 to 102.001 mm

- lens: US5191476A/embodiment-2
- source: US5191476A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102.001
- f_number: not given
- half_field_deg: 0.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 17
elements with spherical surfaces only. The focal length is 36 to 102.001 mm, with a half field of
0.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9999 | not given | 0.0104 | 4.0893 | 18.1332 | 15.931 | 43.12101 |
| 2 | 60 | not given | not given | 19.2524 | 11.6433 | 9.7578 | 51.887091 |
| 3 | 102.0008 | not given | not given | 32.4768 | 5.5205 | 6.587 | 58.127006 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.001 | 2.2 | 1.86074 / 23 | element 1 |
| 2 | 77.254 | 11.5 | 1.5186 / 70 | element 2 |
| 3 | -264.69 | 0.1 | air |  |
| 4 | 46.775 | 8.5 | 1.62041 / 60.1 | element 3 |
| 5 | 121.025 | d5 | air |  |
| 6 | 829.431 | 1.7 | 1.7481 / 52.3 | element 4 |
| 7 | 22 | 0.03 | 1.49712 / 55.9 | element 5 |
| 8 | 19.522 | 5.55 | air |  |
| 9 | -68.286 | 2.5 | 1.59507 / 35.5 | element 6 |
| 10 | -31.061 | 1.7 | 1.79668 / 45.4 | element 7 |
| 11 | 62.248 | 0.35 | air |  |
| 12 | 34.73 | 9 | 1.69911 / 27.8 | element 8 |
| 13 | -14.755 | 1.7 | 1.86994 / 39.8 | element 9 |
| 14 | -292.136 | d14 | air |  |
| 15 | 94.29 | 4.3 | 1.4645 / 65.8 | element 10 |
| 16 | -100.001 | 3 | air |  |
| 17 | 46.323 | 10.3 | 1.51823 / 58.9 | element 11 |
| 18 | -27.173 | 2 | 1.86074 / 23 | element 12 |
| 19 | -77.467 | d19 | air |  |
| 20 | 57.255 | 6 | 1.79631 / 40.9 | element 13 |
| 21 | -75.244 | 0.15 | air |  |
| 22 | 30.552 | 3.9 | 1.56883 / 56 | element 14 |
| 23 | 88.801 | 3.35 | air |  |
| 24 | -97.793 | 1.85 | 1.80384 / 33.9 | element 15 |
| 25 | 28.388 | 4.8 | air |  |
| 26 | -80.75 | 0.05 | 1.49712 / 55.9 | element 16 |
| 27 | -70 | 2.5 | 1.51823 / 58.9 | element 17 |
| 28 | -50.329 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9999 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.123 | mm | 0.172 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.8897 | mm | 0.208 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.0008 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.1296 | mm | 0.233 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
