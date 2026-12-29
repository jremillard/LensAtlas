# Zoom lens, 15 elements, 70 to 243 mm, f/3.7 to 4.6

- lens: US4662724A/example-5
- source: US4662724A
- example: Example 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 243
- f_number: 3.7 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Telephoto zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 70 to 243 mm at f/3.7 to 4.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5 behind surface 22, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 70 | 3.7 | not given | 1.39 | 29.67 | 0.74 | 42.013167 |
| 2 | 130.5 | 4.2 | not given | 30.86 | 17.83 | 0.79 | 53.789271 |
| 3 | 243 | 4.6 | not given | 52.09 | 1.52 | 8.61 | 62.237517 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.309 | 1.7 | 1.7495 / 35.2 | element 1 |
| 2 | 69.405 | 8.5 | 1.48749 / 70.2 | element 2 |
| 3 | -615.405 | 0.2 | air |  |
| 4 | 84.893 | 8 | 1.48749 / 70.2 | element 3 |
| 5 | -353.607 | d5 | air |  |
| 6 | -224.234 | 2.3 | 1.69895 / 30.1 | element 4 |
| 7 | -89.087 | 0.89 | 1.79668 / 45.5 | element 5 |
| 8 | 44.83 | 5.63 | air |  |
| 9 | -35.025 | 0.89 | 1.58913 / 61.2 | element 6 |
| 10 | 68.031 | 3.95 | 1.90837 / 23.2 | element 7 |
| 11 | -250.284 | d11 | air |  |
| 12 | 154.897 | 3.8 | 1.53172 / 49.1 | element 8 |
| 13 | -107.761 | 0.2 | air |  |
| 14 | 78.754 | 6.8 | 1.4645 / 65.8 | element 9 |
| 15 | -45.776 | 1.5 | 1.79504 / 28.6 | element 10 |
| 16 | -181.056 | d16 | air |  |
| 17 | 55.616 | 5 | 1.6172 / 54 | element 11 |
| 18 | -240.894 | 3.9 | air |  |
| 19 | -374.065 | 3.2 | 1.4645 / 65.8 | element 12 |
| 20 | -71.466 | 1.4 | air |  |
| 21 | -71.924 | 1.6 | 1.80518 / 25.4 | element 13 |
| 22 | -241.85 | 46.2 | air |  |
| 23 | -22.284 | 2.3 | 1.6968 / 55.6 | element 14 |
| 24 | -44.812 | 0.1 | air |  |
| 25 | 155.361 | 2.8 | 1.65128 / 38.2 | element 15 |
| 26 | -136.911 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.01 | mm | 0.168 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 130.5 | mm | 0.522 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.8 | mm | 0.215 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 243 | mm | 0.972 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.29 | mm | 0.249 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table in the description prints 0.5. The claim with the same table, and the example with
  the same scale, have 5.0.
