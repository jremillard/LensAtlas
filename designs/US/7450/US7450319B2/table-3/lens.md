# Zoom lens, 12 elements, 40.9 to 146.8 mm, f/4.1 to 5.8

- lens: US7450319B2/table-3
- source: US7450319B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.9 to 146.8
- f_number: 4.1 to 5.8
- half_field_deg: 15.25 to 4.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 40.9 to 146.8 mm at f/4.1 to 5.8, with a half field of 15.25 to
4.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d22 |
|---|---|---|---|---|---|---|
| 1 | 40.9 | 4.1 | 15.25 | 2.3 | 17.45 | 28.6 |
| 2 | 77.5 | 4.8 | 8.2 | 37.54 | 10.72 | 34.03 |
| 3 | 146.8 | 5.8 | 4.35 | 48.16 | 2.1 | 54.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.435 | 4.99 | 1.6031 / 60.6 | element 1 |
| 2 | -108.218 | 2.1 | 1.8467 / 23.8 | element 2 |
| 3 | -258.821 | d3 | air |  |
| 4 | 35.358 | 1.29 | 1.8052 / 25.4 | element 3 |
| 5 | 19.53 | 4.36 | air |  |
| 6 | -56.727 | 1.01 | 1.5168 / 64.2 | element 4 |
| 7 | 20.161 | 2.76 | 1.8467 / 23.8 | element 5 |
| 8 | 227.061 | 1.27 | air |  |
| 9 | -26.367 | 1 | 1.7725 / 49.6 | element 6 |
| 10 | -231.956 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 69.809 | 3.46 | 1.4875 / 70.2 | element 7 |
| 13 | -34.889 | 0.15 | air |  |
| 14 | 24.145 | 5.02 | 1.497 / 81.5 | element 8 |
| 15 | -24.145 | 1.18 | 1.801 / 35 | element 9 |
| 16 | -481.556 | 13.78 | air |  |
| 17 | -41.103 | 2.08 | 1.575 / 41.5 | element 10 |
| 18 | -22.222 | 0.3 | air |  |
| 19 | 97.372 | 1.83 | 1.5168 / 64.2 | element 11 |
| 20 | -97.372 | 6.85 | air |  |
| 21 | -16.713 | 0.94 | 1.7725 / 49.6 | element 12 |
| 22 | -40.204 | d22 | air |  |
| 23 | infinity | 4.63 | 1.5163 / 64.1 |  |
| 24 | infinity | 2.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.9 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 77.5 | mm | 0.31 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 146.8 | mm | 0.587 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
