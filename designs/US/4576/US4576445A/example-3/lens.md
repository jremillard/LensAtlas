# Zoom lens, 17 elements, 36 to 102 mm, f/3.57

- lens: US4576445A/example-3
- source: US4576445A
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.57
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 36 to 102 mm at f/3.57. The table gives 3 positions.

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
| 1 | 36 | 3.57 | not given | 0.61 | 16.389 | 9.57 | 47.438296 |
| 2 | 60.597 | 3.57 | not given | 10.38 | 10.103 | 6.086 | 57.208834 |
| 3 | 102 | 3.57 | not given | 19.153 | 5.687 | 1.728 | 65.986117 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126 | 1.2 | 1.86074 / 23 | element 1 |
| 2 | 53.8 | 8.5 | 1.56883 / 56 | element 2 |
| 3 | -715 | 0.2 | air |  |
| 4 | 43.5 | 6.6 | 1.6935 / 53.8 | element 3 |
| 5 | 227.997 | d5 | air |  |
| 6 | 198 | 0.9 | 1.84042 / 43.3 | element 4 |
| 7 | 19.3 | 5 | air |  |
| 8 | 684.623 | 4.4 | 1.7847 / 26.1 | element 5 |
| 9 | -23.8 | 0.9 | 1.78797 / 47.5 | element 6 |
| 10 | 82.5 | 0.9 | air |  |
| 11 | 26 | 1.8 | 1.80518 / 25.4 | element 7 |
| 12 | 30.823 | d12 | air |  |
| 13 | -21.78 | 1 | 1.6935 / 53.8 | element 8 |
| 14 | 32.384 | 5.4 | 1.79631 / 41 | element 9 |
| 15 | -53.85 | d15 | air |  |
| 16 | 99.366 | 3.8 | 1.62041 / 60.4 | element 10 |
| 17 | -74.78 | 0.2 | air |  |
| 18 | 77.588 | 7.1 | 1.56384 / 60.8 | element 11 |
| 19 | -27.224 | 1 | 1.79504 / 28.6 | element 12 |
| 20 | -67.643 | 0.2 | air |  |
| 21 | 32.846 | 5.6 | 1.48749 / 70.2 | element 13 |
| 22 | -265.336 | 7.1 | air |  |
| 23 | -151.036 | 5.5 | 1.80454 / 39.6 | element 14 |
| 24 | 29.181 | 2.6 | air |  |
| 25 | 690.119 | 2.7 | 1.62041 / 60.4 | element 15 |
| 26 | -50.204 | 0.2 | air |  |
| 27 | 41.405 | 7.1 | 1.51118 / 50.9 | element 16 |
| 28 | -22.753 | 1 | 1.78797 / 47.5 | element 17 |
| 29 | -149.953 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.438 | mm | 0.19 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 60.597 | mm | 0.242 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.208 | mm | 0.229 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.981 | mm | 0.264 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it moves together with the third lens group.
- Field: the text gives a largest full angle of about 60 degrees for this kind of lens.
