# Zoom lens, 11 elements, 100 to 171.6 mm, f/4.6 to 5.7

- lens: US4735493A/example-5
- source: US4735493A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 171.6
- f_number: 4.6 to 5.7
- half_field_deg: 38.1 to 24.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wipe-angle zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 100 to 171.6 mm at f/4.6 to 5.7,
with a half field of 38.1 to 24.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d19 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.6 | 38.1 | 52.255 | 37.835 | 140.681204 |
| 2 | 132.7 | not given | not given | 23.649 | 21.344 | 172.432962 |
| 3 | 171.6 | 5.7 | 24.4 | 5.023 | 12.439 | 208.182733 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 406.769 | 9.26 | 1.7432 / 49.3 | element 1 |
| 2 | 3091.088 | 0.35 | air |  |
| 3 | 286.126 | 4.78 | 1.7432 / 49.3 | element 2 |
| 4 | 59.1 | 23.54 | air |  |
| 5 | -800.463 | 4.43 | 1.7859 / 44.2 | element 3 |
| 6 | 98.071 | 6.96 | air |  |
| 7 | 92.711 | 14.78 | 1.80518 / 25.4 | element 4 |
| 8 | 615.865 | d8 | air |  |
| 9 | 250.119 | 17.7 | 1.6968 / 55.5 | element 5 |
| 10 | -81.21 | 4.8 | 1.80518 / 25.4 | element 6 |
| 11 | -211.702 | d11 | air |  |
| 12 | 65.098 | 23.01 | 1.744 / 44.7 | element 7 |
| 13 | -383.188 | 3.97 | 1.80518 / 25.4 | element 8 |
| 14 | 6749.95 | 4.34 | air |  |
| 15 | -125.702 | 3.54 | 1.60738 / 56.8 | element 9 |
| 16 | 67.5 | 2.02 | air |  |
| 17 | 226.509 | 4.09 | 1.834 / 37.2 | element 10 |
| 18 | 52.444 | 13.03 | 1.51633 / 64.1 | element 11 |
| 19 | -65.654 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 132.7 | mm | 0.531 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 171.6 | mm | 0.686 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is usually within or just in front of the rear group
  (surface 12 on) and moves with it.
