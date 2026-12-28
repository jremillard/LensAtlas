# Zoom lens, 19 elements, 71.5 to 194 mm, f/2.88

- lens: US7599124B2/embodiment-2
- source: US7599124B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 194
- f_number: 2.88
- half_field_deg: 17.5 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Telephoto zoom lens". It has 19 elements with
spherical surfaces only. The focal length is 71.5 to 194 mm at f/2.88, with a half field of 17.5 to
6.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 71.5 | 2.88 | 17.5 | 18.88 | 1.588 | 30.121 | 13.421 |
| 2 | 116.9 | 2.88 | 10.5 | 18.99 | 22.737 | 20.577 | 1.816 |
| 3 | 194 | 2.88 | 6.25 | 18.99 | 36.836 | 2.672 | 5.622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.7735 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 74.6839 | 10 | 1.48749 / 70.2 | element 2 |
| 3 | -4608.9863 | d3 | air |  |
| 4 | 147.3139 | 2 | 1.80518 / 25.4 | element 3 |
| 5 | 99.4765 | 8 | 1.497 / 81.6 | element 4 |
| 6 | 845.5814 | 0.2 | air |  |
| 7 | 86.2302 | 8 | 1.497 / 81.6 | element 5 |
| 8 | -537.2767 | d8 | air |  |
| 9 | -750.6938 | 4 | 1.80518 / 25.4 | element 6 |
| 10 | -71.8458 | 1.5 | 1.7725 / 49.6 | element 7 |
| 11 | 45.2761 | 5 | air |  |
| 12 | -112.0637 | 1.2 | 1.48749 / 70.2 | element 8 |
| 13 | 47.1833 | 4 | 1.80518 / 25.4 | element 9 |
| 14 | 216.6493 | 3.8 | air |  |
| 15 | -62.1003 | 1.2 | 1.7725 / 49.6 | element 10 |
| 16 | -600.9493 | d16 | air |  |
| 17 | -221.4068 | 4 | 1.6968 / 55.5 | element 11 |
| 18 | -86.3703 | 0.2 | air |  |
| 19 | 213.1997 | 7 | 1.51633 / 64.2 | element 12 |
| 20 | -47.6529 | 1.2 | 1.71736 / 29.5 | element 13 |
| 21 | -120.4839 | d21 | air |  |
| 22 | 65.3145 | 4.5 | 1.48749 / 70.2 | element 14 |
| 23 | 462.6483 | 0.2 | air |  |
| 24 | 34.3915 | 6 | 1.497 / 81.6 | element 15 |
| 25 | 136.2786 | 3 | air |  |
| 26 | infinity | 6 | air | stop |
| 27 | -528.3799 | 2 | 1.64769 / 33.8 | element 16 |
| 28 | 53.4868 | 20 | air |  |
| 29 | 112.8329 | 4 | 1.51633 / 64.2 | element 17 |
| 30 | -82.7673 | 20 | air |  |
| 31 | -24.5534 | 1.5 | 1.7725 / 49.6 | element 18 |
| 32 | -67.5273 | 0.2 | air |  |
| 33 | 60.5735 | 5 | 1.62004 / 36.3 | element 19 |
| 34 | -387.9204 | 40.756 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 116.9 | mm | 0.468 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The aberration charts give an image height of 14.5 mm, which does not agree with these field
  angles (they correspond to about 22 mm).
