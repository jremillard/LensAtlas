# Zoom lens, 15 elements, 70 to 243 mm, f/3.5 to 4.6

- lens: US4662724A/example-7
- source: US4662724A
- example: Example 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 243
- f_number: 3.5 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Telephoto zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 70 to 243 mm at f/3.5 to 4.6. The table gives 3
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
| 1 | 70 | 3.5 | not given | 1.74 | 29.18 | 2.88 | 40.826386 |
| 2 | 130.5 | 4.1 | not given | 28.99 | 16.82 | 1.05 | 55.021775 |
| 3 | 243 | 4.6 | not given | 50.43 | 0.74 | 7.67 | 64.465685 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.369 | 1.7 | 1.7495 / 35.2 | element 1 |
| 2 | 69.47 | 8.5 | 1.48749 / 70.2 | element 2 |
| 3 | -616.15 | 0.2 | air |  |
| 4 | 84.464 | 8 | 1.48749 / 70.2 | element 3 |
| 5 | -361.706 | d5 | air |  |
| 6 | -223.202 | 2.3 | 1.69895 / 30.1 | element 4 |
| 7 | -93.948 | 0.9 | 1.79668 / 45.5 | element 5 |
| 8 | 45.471 | 5.7 | air |  |
| 9 | -35.786 | 0.9 | 1.58913 / 61.2 | element 6 |
| 10 | 68.805 | 4 | 1.90837 / 23.2 | element 7 |
| 11 | -265.274 | d11 | air |  |
| 12 | 154.694 | 3.8 | 1.53172 / 49.1 | element 8 |
| 13 | -105.111 | 0.2 | air |  |
| 14 | 87.068 | 6.8 | 1.4645 / 65.8 | element 9 |
| 15 | -45.767 | 1.5 | 1.79504 / 28.6 | element 10 |
| 16 | -163.454 | d16 | air |  |
| 17 | 55.18 | 5 | 1.6172 / 54 | element 11 |
| 18 | -246.345 | 3.9 | air |  |
| 19 | -374.49 | 3.2 | 1.4645 / 65.8 | element 12 |
| 20 | -71.514 | 1.4 | air |  |
| 21 | -72.192 | 1.6 | 1.80518 / 25.4 | element 13 |
| 22 | -252.637 | 46.2 | air |  |
| 23 | -22.726 | 2.3 | 1.713 / 54 | element 14 |
| 24 | -41.204 | 0.1 | air |  |
| 25 | 155.945 | 2.8 | 1.64831 / 33.8 | element 15 |
| 26 | -197.882 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.83 | mm | 0.163 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 130.5 | mm | 0.522 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.03 | mm | 0.22 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 243 | mm | 0.972 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.49 | mm | 0.258 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table in the description prints 0.5. The claim with the same table, and the example with
  the same scale, have 5.0.
