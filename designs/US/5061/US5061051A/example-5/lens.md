# Zoom lens, 16 elements, 11.33 to 86.4 mm, f/1.25 to 2

- lens: US5061051A/example-5
- source: US5061051A
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 86.4
- f_number: 1.25 to 2
- half_field_deg: 27.4 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 11.33 to 86.4 mm at f/1.25 to 2, with a half field of
27.4 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.3 behind surface 17, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 1.25 | 27.4 | 0.8000 | 31.6999 | 3.1996 | 8.259131 |
| 2 | 31.49 | not given | not given | 21.1648 | 8.4961 | 6.0390 | 8.188639 |
| 3 | 86.4 | 2 | 3.5 | 32.6200 | 2.5197 | 0.5603 | 8.156859 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.122 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 49.045 | 8.75 | 1.713 / 53.9 | element 2 |
| 3 | -152.545 | 0.2 | air |  |
| 4 | 38.677 | 4.35 | 1.713 / 53.9 | element 3 |
| 5 | 82.62 | d5 | air |  |
| 6 | 43.789 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 14.511 | 5.4 | air |  |
| 8 | -18.95 | 0.65 | 1.6968 / 55.5 | element 5 |
| 9 | 18.95 | 3 | 1.84666 / 23.8 | element 6 |
| 10 | -1221.811 | d10 | air |  |
| 11 | -22.705 | 0.75 | 1.713 / 53.9 | element 7 |
| 12 | 139.081 | 1.75 | 1.80518 / 25.4 | element 8 |
| 13 | -230.657 | d13 | air |  |
| 14 | -150 | 3.35 | 1.58913 / 61.2 | element 9 |
| 15 | -35.448 | 0.2 | air |  |
| 16 | -654.012 | 5.2 | 1.6968 / 55.5 | element 10 |
| 17 | -29.615 | 2.9 | air |  |
| 18 | 33.834 | 5.8 | 1.6968 / 55.5 | element 11 |
| 19 | -95.149 | 2 | air |  |
| 20 | -35.859 | 1 | 1.84666 / 23.8 | element 12 |
| 21 | 155.152 | 0.2 | air |  |
| 22 | 22.564 | 3.7 | 1.48749 / 70.2 | element 13 |
| 23 | 40.653 | 13.04 | air |  |
| 24 | 90.001 | 3.4 | 1.48749 / 70.2 | element 14 |
| 25 | -40.839 | 0.2 | air |  |
| 26 | 33.522 | 0.8 | 1.801 / 35 | element 15 |
| 27 | 12.155 | 2.66 | air |  |
| 28 | 15.348 | 6.4 | 1.62299 / 58.2 | element 16 |
| 29 | -98.075 | 5 | air |  |
| 30 | infinity | 5.1 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 31.49 | mm | 0.126 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 86.4 | mm | 0.346 | printed | lens table of Example 5 in text.md |
| bf_1 | back focal length, from the last surface | position 1 | 8.26 | mm | 0.03 | printed | lens table of Example 5 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 58.46 | mm | 0.468 | printed | lens table of Example 5 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -14.66 | mm | 0.117 | printed | lens table of Example 5 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 13 |  | -36.92 | mm | 0.295 | printed | lens table of Example 5 in text.md |
| f_g4 | focal length, fourth group, surfaces 14 to 17 |  | 28.92 | mm | 0.231 | printed | lens table of Example 5 in text.md |
| f_g5 | focal length, fifth group, surfaces 18 to 29 |  | 39 | mm | 0.312 | printed | lens table of Example 5 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 18 to 23 |  | 91.02 | mm | 0.728 | printed | lens table of Example 5 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 24 to 29 |  | 40.32 | mm | 0.323 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent prints a back focal length of 8.26 mm (from the last surface of the table), a total
  length of 131.96 mm and the exit pupil -134.9 mm from the image.
- Radius 21 is printed as -155.152. Taken as +155.152: then the front part of the fifth group has
  its printed focal length of 91.02 mm (with the minus sign it would be 48.2 mm), and the focal
  lengths and the back focal length agree at all three positions.
