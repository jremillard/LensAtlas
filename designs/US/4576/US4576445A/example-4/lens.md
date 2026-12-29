# Zoom lens, 17 elements, 28.8 to 102 mm, f/4.05

- lens: US4576445A/example-4
- source: US4576445A
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 102
- f_number: 4.05
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 28.8 to 102 mm at f/4.05. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.05 | not given | 0.347 | 13.196 | 12.186 | 38.357492 |
| 2 | 54.011 | 4.05 | not given | 10.882 | 7.288 | 7.559 | 48.892321 |
| 3 | 102 | 4.05 | not given | 20.229 | 3.783 | 1.717 | 58.240629 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1.1 | 1.86074 / 23 | element 1 |
| 2 | 56 | 9.8 | 1.5186 / 70.1 | element 2 |
| 3 | -335 | 0.2 | air |  |
| 4 | 39.38 | 5.9 | 1.7481 / 52.3 | element 3 |
| 5 | 145.652 | d5 | air |  |
| 6 | 133.863 | 0.8 | 1.90265 / 35.8 | element 4 |
| 7 | 16.68 | 4.6 | air |  |
| 8 | 250 | 4.3 | 1.80518 / 25.4 | element 5 |
| 9 | -22.4 | 0.8 | 1.77279 / 49.4 | element 6 |
| 10 | 43.787 | 0.2 | air |  |
| 11 | 24.096 | 1.5 | 1.80518 / 25.4 | element 7 |
| 12 | 35.68 | d12 | air |  |
| 13 | -18.97 | 1 | 1.6935 / 53.8 | element 8 |
| 14 | 31 | 5.3 | 1.79631 / 41 | element 9 |
| 15 | -43.44 | d15 | air |  |
| 16 | 89.634 | 3.4 | 1.62041 / 60.3 | element 10 |
| 17 | -71.095 | 0.2 | air |  |
| 18 | 70.847 | 5.8 | 1.56384 / 60.8 | element 11 |
| 19 | -25.131 | 0.9 | 1.79504 / 28.6 | element 12 |
| 20 | -63.76 | 0.2 | air |  |
| 21 | 28.913 | 5.2 | 1.4645 / 65.8 | element 13 |
| 22 | -281.627 | 6.6 | air |  |
| 23 | -179.055 | 4.9 | 1.90265 / 35.8 | element 14 |
| 24 | 28.281 | 2.1 | air |  |
| 25 | 183 | 3.6 | 1.51454 / 54.6 | element 15 |
| 26 | -35.445 | 0.2 | air |  |
| 27 | 36.991 | 8 | 1.51118 / 50.9 | element 16 |
| 28 | -21.003 | 0.9 | 1.78797 / 47.5 | element 17 |
| 29 | -258.281 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.357 | mm | 0.153 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 54.011 | mm | 0.216 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.891 | mm | 0.196 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.239 | mm | 0.233 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it moves together with the third lens group.
- Field: the text gives a largest full angle of more than 70 degrees for this kind of lens.
