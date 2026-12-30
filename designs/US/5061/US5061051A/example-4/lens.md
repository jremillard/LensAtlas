# Zoom lens, 16 elements, 11.33 to 86.36 mm, f/1.25 to 2

- lens: US5061051A/example-4
- source: US5061051A
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 86.36
- f_number: 1.25 to 2
- half_field_deg: 27.3 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 11.33 to 86.36 mm at f/1.25 to 2, with a half field of
27.3 to 3.5 degrees. The table gives 3 positions.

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
| 1 | 11.33 | 1.25 | 27.3 | 0.8000 | 29.6804 | 3.8195 | 8.258757 |
| 2 | 31.27 | not given | not given | 19.7869 | 8.2612 | 6.2519 | 8.208591 |
| 3 | 86.36 | 2 | 3.5 | 30.4670 | 3.3609 | 0.4721 | 8.146092 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.536 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 47.894 | 8.6 | 1.713 / 53.9 | element 2 |
| 3 | -147.707 | 0.2 | air |  |
| 4 | 36.045 | 4.6 | 1.713 / 53.9 | element 3 |
| 5 | 75.617 | d5 | air |  |
| 6 | 43.488 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 14.053 | 5.4 | air |  |
| 8 | -18.57 | 0.7 | 1.713 / 53.9 | element 5 |
| 9 | 18.57 | 3.1 | 1.84666 / 23.8 | element 6 |
| 10 | -386.793 | d10 | air |  |
| 11 | -21.073 | 0.8 | 1.6968 / 55.5 | element 7 |
| 12 | 365.76 | 1.6 | 1.69895 / 30.1 | element 8 |
| 13 | -147.18 | d13 | air |  |
| 14 | -120 | 2.3 | 1.62299 / 58.2 | element 9 |
| 15 | -44.64 | 0.2 | air |  |
| 16 | 179.207 | 7 | 1.62299 / 58.2 | element 10 |
| 17 | -27.37 | 2.9 | air |  |
| 18 | 63.851 | 5 | 1.713 / 53.9 | element 11 |
| 19 | -65.49 | 2.4 | air |  |
| 20 | -27.949 | 1.2 | 1.84666 / 23.8 | element 12 |
| 21 | -101.616 | 0.2 | air |  |
| 22 | 24.224 | 4.6 | 1.48749 / 70.2 | element 13 |
| 23 | 76.856 | 13.85 | air |  |
| 24 | -531.485 | 3 | 1.50137 / 56.4 | element 14 |
| 25 | -41.375 | 0.2 | air |  |
| 26 | 29.216 | 1 | 1.84666 / 23.8 | element 15 |
| 27 | 12.025 | 1.85 | air |  |
| 28 | 14.338 | 6.2 | 1.58144 / 40.7 | element 16 |
| 29 | -83.659 | 5 | air |  |
| 30 | infinity | 5.1 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 31.27 | mm | 0.125 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 86.36 | mm | 0.345 | printed | lens table of Example 4 in text.md |
| bf_1 | back focal length, from the last surface | position 1 | 8.26 | mm | 0.03 | printed | lens table of Example 4 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 55.51 | mm | 0.444 | printed | lens table of Example 4 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -14.14 | mm | 0.113 | printed | lens table of Example 4 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 13 |  | -35.6 | mm | 0.285 | printed | lens table of Example 4 in text.md |
| f_g4 | focal length, fourth group, surfaces 14 to 17 |  | 29.38 | mm | 0.235 | printed | lens table of Example 4 in text.md |
| f_g5 | focal length, fifth group, surfaces 18 to 29 |  | 39.16 | mm | 0.313 | printed | lens table of Example 4 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 18 to 23 |  | 68.08 | mm | 0.545 | printed | lens table of Example 4 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 24 to 29 |  | 50.19 | mm | 0.402 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent prints a back focal length of 8.26 mm (from the last surface of the table), a total
  length of 131.96 mm and the exit pupil -105.2 mm from the image.
- Radius 11 is printed as -31.073. Taken as -21.073: then the third group has its printed focal
  length of -35.60 mm (with -31.073 it would be -57.1 mm).
- The index of element 14 (surface 28) is printed as 1.51844 with Abbe number 40.7. Taken as
  1.58144, a glass with this Abbe number: then the rear part of the fifth group has its printed
  focal length of 50.19 mm (with 1.51844 it would be 67.7 mm). With both changes the focal lengths
  and the back focal length agree at all three positions.
