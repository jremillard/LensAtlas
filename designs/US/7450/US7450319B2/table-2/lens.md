# Zoom lens, 12 elements, 40.8 to 146.7 mm, f/4.1 to 5.8

- lens: US7450319B2/table-2
- source: US7450319B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.8 to 146.7
- f_number: 4.1 to 5.8
- half_field_deg: 15.3 to 4.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 40.8 to 146.7 mm at f/4.1 to 5.8, with a half field of 15.3 to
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
| 1 | 40.8 | 4.1 | 15.3 | 2.34 | 17.36 | 28.68 |
| 2 | 77.5 | 4.8 | 8.2 | 35.87 | 10.5 | 34.69 |
| 3 | 146.7 | 5.8 | 4.35 | 46.81 | 2.1 | 55.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.036 | 5.28 | 1.6031 / 60.6 | element 1 |
| 2 | -102.465 | 2.1 | 1.8467 / 23.8 | element 2 |
| 3 | -248.79 | d3 | air |  |
| 4 | 22.968 | 1.09 | 1.8467 / 23.8 | element 3 |
| 5 | 16.162 | 5.69 | air |  |
| 6 | -53.64 | 1.25 | 1.4875 / 70.2 | element 4 |
| 7 | 17.706 | 2.55 | 1.8467 / 23.8 | element 5 |
| 8 | 71.411 | 1.4 | air |  |
| 9 | -29.601 | 1.1 | 1.7725 / 49.6 | element 6 |
| 10 | -1996.707 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 56.884 | 3.4 | 1.497 / 81.5 | element 7 |
| 13 | -37.25 | 0.15 | air |  |
| 14 | 27.088 | 4.81 | 1.4875 / 70.2 | element 8 |
| 15 | -22.581 | 1.17 | 1.9037 / 31.3 | element 9 |
| 16 | -128.399 | 12.75 | air |  |
| 17 | -44.665 | 2.09 | 1.5182 / 58.9 | element 10 |
| 18 | -23.113 | 0.2 | air |  |
| 19 | 485.119 | 1.79 | 1.7618 / 26.5 | element 11 |
| 20 | -55.909 | 8.44 | air |  |
| 21 | -17.929 | 0.88 | 1.9037 / 31.3 | element 12 |
| 22 | -42.416 | d22 | air |  |
| 23 | infinity | 4.63 | 1.5163 / 64.1 |  |
| 24 | infinity | 2.38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.8 | mm | 0.163 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 77.5 | mm | 0.31 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 146.7 | mm | 0.587 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
