# Zoom lens, 14 elements, 70 to 243 mm, f/3.5 to 4.6

- lens: US4662724A/example-9
- source: US4662724A
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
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

A zoom lens by Nippon Kogaku K. K. from the patent "Telephoto zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 70 to 243 mm at f/3.5 to 4.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5 behind surface 20, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 70 | 3.5 | not given | 1.05 | 29.08 | 3.55 | 41.020939 |
| 2 | 135 | 4.1 | not given | 29.39 | 16.16 | 1.18 | 56.324194 |
| 3 | 243 | 4.6 | not given | 49.74 | 1.09 | 7.37 | 65.176491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.317 | 2.3 | 1.7495 / 35.2 | element 1 |
| 2 | 69.451 | 8.2 | 1.48749 / 70.2 | element 2 |
| 3 | -615.521 | 0.2 | air |  |
| 4 | 83.82 | 7.5 | 1.48749 / 70.2 | element 3 |
| 5 | -373.936 | d5 | air |  |
| 6 | -434.886 | 2.2 | 1.58144 / 40.8 | element 4 |
| 7 | -108.061 | 1.2 | 1.78797 / 47.5 | element 5 |
| 8 | 41.33 | 6.1 | air |  |
| 9 | -32.301 | 1.2 | 1.5168 / 64.1 | element 6 |
| 10 | 66.383 | 3.6 | 1.86074 / 23 | element 7 |
| 11 | -288.359 | d11 | air |  |
| 12 | 156.12 | 4 | 1.53172 / 49.1 | element 8 |
| 13 | -89.323 | 0.2 | air |  |
| 14 | 87.077 | 6.8 | 1.4645 / 65.8 | element 9 |
| 15 | -45.772 | 1.5 | 1.79504 / 28.6 | element 10 |
| 16 | -202.448 | d16 | air |  |
| 17 | 51.503 | 7.6 | 1.51823 / 59 | element 11 |
| 18 | -73.065 | 1.4 | air |  |
| 19 | -69.115 | 1.8 | 1.80518 / 25.4 | element 12 |
| 20 | -129.144 | 50.5 | air |  |
| 21 | -22.89 | 2.3 | 1.74443 / 49.5 | element 13 |
| 22 | -39.701 | 0.1 | air |  |
| 23 | 211.61 | 2.8 | 1.64831 / 33.8 | element 14 |
| 24 | -229.277 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.03 | mm | 0.164 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.31 | mm | 0.225 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 243 | mm | 0.972 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.19 | mm | 0.261 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 7 is printed as 108.061 and taken as -108.061. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
