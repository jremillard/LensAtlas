# Zoom lens, 15 elements, 12.729 to 733.822 mm, f/3.89 to 7.49

- lens: US10295807B2/example-5
- source: US10295807B2
- example: Example 5, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.729 to 733.822
- f_number: 3.89 to 7.49
- half_field_deg: 20.8 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements with spherical surfaces only. The focal length is 12.729 to 733.822 mm at f/3.89 to 7.49,
with a half field of 20.8 to 0.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 12.729 | 3.89 | 20.8 | 8.597 | 202.845 | 2.529 |
| 2 | 80.383 | 4.71 | 3.3 | 108.499 | 87.388 | 18.084 |
| 3 | 733.822 | 7.49 | 0.4 | 148.669 | 3.534 | 61.768 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 255.97127 | 2.5 | 1.48749 / 70.24 | element 1 |
| 2 | 106.34514 | 16.235 | 1.497 / 81.54 | element 2 |
| 3 | -417.09106 | 0.398 | air |  |
| 4 | 142.63823 | 13.18 | 1.497 / 81.54 | element 3 |
| 5 | -483.92274 | 4 | 1.801 / 34.97 | element 4 |
| 6 | 570.72629 | d6 | air |  |
| 7 | -115.58671 | 1 | 2.00069 / 25.46 | element 5 |
| 8 | 59.59656 | 3.708 | air |  |
| 9 | -47.5412 | 4.759 | 1.94595 / 17.98 | element 6 |
| 10 | -19.28998 | 1.02 | 1.8044 / 39.59 | element 7 |
| 11 | -1412.36901 | d11 | air |  |
| 12 | 77.13335 | 3.026 | 1.618 / 63.33 | element 8 |
| 13 | -100.02536 | 0.1 | air |  |
| 14 | 49.34256 | 1 | 1.90366 / 31.31 | element 9 |
| 15 | 25.08987 | 4.196 | 1.618 / 63.33 | element 10 |
| 16 | 1056.49837 | d16 | air |  |
| 17 | infinity | 5.019 | air | stop |
| 18 | -55.50822 | 3.319 | 1.6668 / 33.05 | element 11 |
| 19 | 44.99991 | 6.659 | 1.84666 / 23.78 | element 12 |
| 20 | 1430.50742 | 22.976 | air |  |
| 21 | 35.84652 | 1.598 | 1.881 / 40.14 | element 13 |
| 22 | 25.83913 | 2.828 | 1.59522 / 67.73 | element 14 |
| 23 | -67.82242 | 0.827 | air |  |
| 24 | 24.65415 | 0.918 | 1.618 / 63.33 | element 15 |
| 25 | 13.14361 | 20 | air |  |
| 26 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 17.529 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.729 | mm | 0.0509 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 80.383 | mm | 0.322 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 733.822 | mm | 2.94 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
