# Zoom lens, 24 elements, 28.8 to 291.99 mm, f/3.45 to 5.65

- lens: US7196851B2/example-7
- source: US7196851B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 291.99
- f_number: 3.45 to 5.65
- half_field_deg: 36.9 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera incorporating the
same". It has 24 elements with spherical surfaces only. The focal length is 28.8 to 291.99 mm at
f/3.45 to 5.65, with a half field of 36.9 to 4.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d27 | d35 | d41 | d43 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.45 | 36.9 | 1.8 | 39.69 | 2.34 | 16.95 | 1.99 | 8.18 | 38.999891 |
| 2 | 100 | not given | not given | 28.59 | 9.69 | 13.21 | 6.08 | 7.4 | 34.52 | 38.978516 |
| 3 | 291.99 | 5.65 | 4.25 | 62.92 | 1 | 16.29 | 3 | 2.03 | 43.72 | 38.925013 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.551 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 59.47 | 8.7 | 1.496999 / 81.6 | element 2 |
| 3 | 1004.462 | 0.15 | air |  |
| 4 | 68.082 | 6.31 | 1.496999 / 81.6 | element 3 |
| 5 | 830.984 | d5 | air |  |
| 6 | 282.673 | 1.9 | 1.772499 / 49.6 | element 4 |
| 7 | 21.675 | 6.52 | air |  |
| 8 | -153.161 | 1.6 | 1.834807 / 42.7 | element 5 |
| 9 | 53.032 | 0.15 | air |  |
| 10 | 35.15 | 3.49 | 1.698947 / 30.1 | element 6 |
| 11 | 134.601 | 3.08 | air |  |
| 12 | -37.255 | 1.4 | 1.834807 / 42.7 | element 7 |
| 13 | 119.074 | 3.4 | 1.84666 / 23.9 | element 8 |
| 14 | -62.45 | d14 | air |  |
| 15 | infinity | 1.4 | air | stop |
| 16 | 133.785 | 1.5 | 1.805181 / 25.4 | element 9 |
| 17 | 54.93 | 4.41 | 1.48749 / 79.2 | element 10 |
| 18 | -58.595 | 0.15 | air |  |
| 19 | 77.676 | 2.84 | 1.48749 / 79.2 | element 11 |
| 20 | -177.325 | 0.15 | air |  |
| 21 | 44.747 | 2.94 | 1.572501 / 57.7 | element 12 |
| 22 | 304.019 | d22 | air |  |
| 23 | -123.489 | 1.5 | 1.651597 / 58.5 | element 13 |
| 24 | 183.723 | 1.46 | air |  |
| 25 | -78.748 | 1.5 | 1.622992 / 58.2 | element 14 |
| 26 | 30.113 | 3.6 | 1.805181 / 25.4 | element 15 |
| 27 | 113.618 | d27 | air |  |
| 28 | 446.193 | 1.5 | 1.84666 / 23.9 | element 16 |
| 29 | 35.578 | 6.64 | 1.48749 / 79.2 | element 17 |
| 30 | -39.083 | 0.15 | air |  |
| 31 | 171.593 | 3.26 | 1.517417 / 52.4 | element 18 |
| 32 | -89.047 | 0.15 | air |  |
| 33 | 36.619 | 6.41 | 1.496999 / 81.5 | element 19 |
| 34 | -61.736 | 1.5 | 1.806098 / 41 | element 20 |
| 35 | -142.697 | d35 | air |  |
| 36 | 234.444 | 1.5 | 1.834807 / 42.7 | element 21 |
| 37 | 23.318 | 0.48 | air |  |
| 38 | 24.136 | 9.74 | 1.620041 / 36.3 | element 22 |
| 39 | -29.954 | 0.15 | air |  |
| 40 | -31.189 | 1.8 | 1.712995 / 53.9 | element 23 |
| 41 | 42.831 | d41 | air |  |
| 42 | -60.465 | 4 | 1.48749 / 79.2 | element 24 |
| 43 | -39.054 | d43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 291.99 | mm | 1.17 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
