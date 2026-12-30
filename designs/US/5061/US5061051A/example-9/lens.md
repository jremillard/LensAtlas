# Zoom lens, 16 elements, 8.3 to 94.08 mm, f/1.44 to 2.57

- lens: US5061051A/example-9
- source: US5061051A
- example: Example 9, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.3 to 94.08
- f_number: 1.44 to 2.57
- half_field_deg: 27.15 to 2.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 8.3 to 94.08 mm at f/1.44 to 2.57, with a half field of
27.15 to 2.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.6 behind surface 17, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 8.3 | 1.44 | 27.15 | 1.0000 | 33.3014 | 2.9986 | 6.617185 |
| 2 | 28.98 | not given | not given | 22.9640 | 6.8767 | 7.4593 | 6.618394 |
| 3 | 94.08 | 2.57 | 2.35 | 33.3000 | 3.4002 | 0.5998 | 6.624583 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.57 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 41.517 | 8 | 1.62299 / 58.2 | element 2 |
| 3 | -131.769 | 0.2 | air |  |
| 4 | 37.273 | 4.4 | 1.65844 / 50.9 | element 3 |
| 5 | 124.65 | d5 | air |  |
| 6 | 56.351 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 13.185 | 4.2 | air |  |
| 8 | -16.461 | 0.65 | 1.6968 / 55.5 | element 5 |
| 9 | 16.461 | 2.2 | 1.84666 / 23.8 | element 6 |
| 10 | 269.363 | d10 | air |  |
| 11 | -23.237 | 0.75 | 1.7725 / 49.6 | element 7 |
| 12 | 160.01 | 1.45 | 1.84666 / 23.8 | element 8 |
| 13 | -160.01 | d13 | air |  |
| 14 | -769.025 | 2.55 | 1.58913 / 61.2 | element 9 |
| 15 | -36.663 | 0.2 | air |  |
| 16 | 347.762 | 4.3 | 1.58913 / 61.2 | element 10 |
| 17 | -28.187 | 5 | air |  |
| 18 | 34.057 | 4.2 | 1.65844 / 50.9 | element 11 |
| 19 | -69.952 | 1.5 | air |  |
| 20 | -31.209 | 0.8 | 1.84666 / 23.8 | element 12 |
| 21 | 501.526 | 0.2 | air |  |
| 22 | 20.878 | 3.1 | 1.48749 / 70.2 | element 13 |
| 23 | 61.252 | 13.65 | air |  |
| 24 | 57.783 | 2.3 | 1.48749 / 70.2 | element 14 |
| 25 | -57.783 | 0.2 | air |  |
| 26 | 23.755 | 0.7 | 1.834 / 58.2 | element 15 |
| 27 | 9.886 | 3.11 | air |  |
| 28 | 12.874 | 4 | 1.58913 / 61.2 | element 16 |
| 29 | -73.984 | 4.32 | air |  |
| 30 | infinity | 5.1 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3 | mm | 0.05 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 28.98 | mm | 0.116 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 94.08 | mm | 0.376 | printed | lens table of Example 9 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 53.55 | mm | 0.428 | printed | lens table of Example 9 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -11.41 | mm | 0.0913 | printed | lens table of Example 9 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 13 |  | -36.67 | mm | 0.293 | printed | lens table of Example 9 in text.md |
| f_g4 | focal length, fourth group, surfaces 14 to 17 |  | 27.09 | mm | 0.217 | printed | lens table of Example 9 in text.md |
| f_g5 | focal length, fifth group, surfaces 18 to 29 |  | 33.66 | mm | 0.269 | printed | lens table of Example 9 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 18 to 23 |  | 60.81 | mm | 0.486 | printed | lens table of Example 9 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 24 to 29 |  | 37.85 | mm | 0.303 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a back focal length of 6.62 mm (from the last surface of the table), a total
  length of 123.00 mm and the exit pupil -201.5 mm from the image.
- Element 14 (surface 26) is printed with index 1.83400 and Abbe number 58.2. The glass with this
  index in the other examples has 37.2. Left as printed.
