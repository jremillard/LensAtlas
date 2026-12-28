# Telephoto lens, 13 elements, 100 mm, f/1.9

- lens: US9651760B2/example-4
- source: US9651760B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements with spherical surfaces only. The focal length is 100 mm at f/1.9, with a half field
of 5.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.7038 | 4.6287 | 1.48749 / 70.24 | element 1 |
| 2 | 165.6445 | 0.5569 | air |  |
| 3 | 102.3409 | 6.7598 | 1.84666 / 23.78 | element 2 |
| 4 | 1139.6874 | 0.3939 | air |  |
| 5 | 48.1118 | 10.2518 | 1.497 / 81.54 | element 3 |
| 6 | -206.4169 | 3.8979 | 1.95375 / 32.32 | element 4 |
| 7 | 115.1095 | 2.1361 | air |  |
| 8 | 85.6576 | 3.1884 | 1.80518 / 25.42 | element 5 |
| 9 | 35.7581 | 6.5044 | 1.53775 / 74.7 | element 6 |
| 10 | 811.1627 | 1.05 | air |  |
| 11 | -800.9298 | 2.784 | 1.497 / 81.54 | element 7 |
| 12 | 34.7658 | 12.71 | air |  |
| 13 | infinity | 0.0556 | air | stop |
| 14 | 49.8608 | 2.2329 | 1.7847 / 26.29 | element 8 |
| 15 | 22.7573 | 6.7512 | 1.53775 / 74.7 | element 9 |
| 16 | -104.9717 | 2.1159 | air |  |
| 17 | 93.1483 | 5.7744 | 1.92286 / 18.9 | element 10 |
| 18 | -27.929 | 7.3129 | 1.76182 / 26.52 | element 11 |
| 19 | 450.2841 | 0.8896 | air |  |
| 20 | -2701.4944 | 6.3205 | 1.80518 / 25.42 | element 12 |
| 21 | 20.9025 | 6.5929 | air |  |
| 22 | 22.7752 | 8.3257 | 1.62588 / 35.7 | element 13 |
| 23 | 44.4258 | 12.6732 | air |  |
| 24 | infinity | 1.1136 | 1.51633 / 64.14 |  |
| 25 | infinity | 3.6881 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
