# Zoom lens, 13 elements, 12.753 to 735.192 mm, f/3.9 to 7.44

- lens: US10295807B2/example-2
- source: US10295807B2
- example: Example 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.753 to 735.192
- f_number: 3.9 to 7.44
- half_field_deg: 20.8 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements with spherical surfaces only. The focal length is 12.753 to 735.192 mm at f/3.9 to 7.44,
with a half field of 20.8 to 0.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 12.753 | 3.9 | 20.8 | 8.217 | 200.368 | 2.57 |
| 2 | 80.533 | 3.89 | 3.3 | 99.222 | 90.382 | 21.552 |
| 3 | 735.192 | 7.44 | 0.4 | 134.665 | 3.471 | 73.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.96674 | 2.52 | 1.5168 / 64.2 | element 1 |
| 2 | 89.5781 | 19.306 | 1.497 / 81.54 | element 2 |
| 3 | -334.49552 | 0.1 | air |  |
| 4 | 124.91815 | 11.777 | 1.497 / 81.54 | element 3 |
| 5 | infinity | 1.186 | air |  |
| 6 | -1114.04803 | 4 | 1.7495 / 35.28 | element 4 |
| 7 | 307.73374 | d7 | air |  |
| 8 | -127.90411 | 1 | 2.00069 / 25.46 | element 5 |
| 9 | 64.96425 | 4.9 | air |  |
| 10 | -46.51945 | 6.385 | 1.94595 / 17.98 | element 6 |
| 11 | -21.29165 | 1.02 | 1.7859 / 44.2 | element 7 |
| 12 | 440.99164 | d12 | air |  |
| 13 | 89.62122 | 3.704 | 1.618 / 63.33 | element 8 |
| 14 | -105.03844 | 0.1 | air |  |
| 15 | 54.90015 | 1 | 1.90366 / 31.31 | element 9 |
| 16 | 28.2374 | 5.02 | 1.618 / 63.33 | element 10 |
| 17 | 928.71657 | d17 | air |  |
| 18 | infinity | 4.719 | air | stop |
| 19 | -51.6299 | 1.095 | 1.51823 / 58.9 | element 11 |
| 20 | -103.58156 | 35.333 | air |  |
| 21 | -195.58114 | 2.501 | 1.51823 / 58.9 | element 12 |
| 22 | -33.67121 | 0.993 | air |  |
| 23 | 14.14366 | 2.048 | 1.8044 / 39.59 | element 13 |
| 24 | 10.9919 | 20 | air |  |
| 25 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 11.011 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.753 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 80.533 | mm | 0.322 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 735.192 | mm | 2.94 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
