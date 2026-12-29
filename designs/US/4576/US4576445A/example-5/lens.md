# Zoom lens, 17 elements, 28.8 to 102 mm, f/4.05

- lens: US4576445A/example-5
- source: US4576445A
- example: Example 5, in text.md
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
| 1 | 28.8 | 4.05 | not given | 0.437 | 13.117 | 12.227 | 38.311196 |
| 2 | 54.011 | 4.05 | not given | 10.972 | 7.209 | 7.599 | 48.848165 |
| 3 | 102 | 4.05 | not given | 20.319 | 3.704 | 1.758 | 58.193268 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.6 | 1.1 | 1.90837 / 23.2 | element 1 |
| 2 | 55.9 | 9.8 | 1.5186 / 70.1 | element 2 |
| 3 | -334 | 0.2 | air |  |
| 4 | 39.185 | 5.9 | 1.7481 / 52.3 | element 3 |
| 5 | 147.595 | d5 | air |  |
| 6 | 134.5 | 0.8 | 1.90265 / 35.8 | element 4 |
| 7 | 16.7 | 4.6 | air |  |
| 8 | 280 | 4.3 | 1.80518 / 25.4 | element 5 |
| 9 | -22.4 | 0.8 | 1.77279 / 49.4 | element 6 |
| 10 | 43.05 | 0.2 | air |  |
| 11 | 24.52 | 1.5 | 1.80518 / 25.4 | element 7 |
| 12 | 37.636 | d12 | air |  |
| 13 | -19.04 | 1 | 1.6935 / 53.8 | element 8 |
| 14 | 31 | 5.3 | 1.79631 / 41 | element 9 |
| 15 | -43.707 | d15 | air |  |
| 16 | 89.6 | 3.4 | 1.62041 / 60.4 | element 10 |
| 17 | -71.4 | 0.2 | air |  |
| 18 | 71.013 | 5.8 | 1.56384 / 60.8 | element 11 |
| 19 | -25.131 | 0.9 | 1.79504 / 28.6 | element 12 |
| 20 | -63.932 | 0.2 | air |  |
| 21 | 28.859 | 5.2 | 1.4645 / 65.8 | element 13 |
| 22 | -272.28 | 6.6 | air |  |
| 23 | -182.586 | 4.9 | 1.87739 / 38.1 | element 14 |
| 24 | 27.644 | 2.1 | air |  |
| 25 | 199.205 | 3.6 | 1.5186 / 70.1 | element 15 |
| 26 | -36.907 | 0.2 | air |  |
| 27 | 36.98 | 8 | 1.51118 / 50.9 | element 16 |
| 28 | -21.004 | 0.9 | 1.78797 / 47.5 | element 17 |
| 29 | -233.437 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.312 | mm | 0.153 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 54.011 | mm | 0.216 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.846 | mm | 0.195 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.193 | mm | 0.233 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it moves together with the third lens group.
- Field: the text gives a largest full angle of more than 70 degrees for this kind of lens.
