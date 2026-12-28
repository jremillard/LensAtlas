# Telephoto lens, 13 elements, 101.25 mm, f/4.39

- lens: US8873160B2/example-5
- source: US8873160B2
- example: Example 5, TABLE-US-00010 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 101.25
- f_number: 4.39
- half_field_deg: 6.22
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is
101.25 mm at f/4.39, with a half field of 6.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1850.029 | 4.5 | 1.68479 / 30.22 | element 1 |
| 2 | -45.61 | 0.1 | air |  |
| 3 | 56.684 | 3.59 | 1.64657 / 58.01 | element 2 |
| 4 | -239.131 | 1.3 | air |  |
| 5 | -46.644 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 1439.275 | 0.1 | air |  |
| 7 | 20.917 | 4.06 | 1.49167 / 69.75 | element 4 |
| 8 | 107.01 | 3.24 | air |  |
| 9 | 137.127 | 1.2 | 1.72833 / 45.39 | element 5 |
| 10 | 14.79 | 3.02 | air |  |
| 11 | -49.22 | 1.2 | 1.6446 / 33.92 | element 6 |
| 12 | 15.367 | 3.07 | 1.8559 / 26.7 | element 7 |
| 13 | -124.726 | 3.66 | air |  |
| 14 | infinity | 7.16 | air | stop |
| 15 | 61.593 | 2.96 | 1.48846 / 70.14 | element 8 |
| 16 | -36.63 | 0.1 | air |  |
| 17 | -2774.053 | 4 | 1.66549 / 57.14 | element 9 |
| 18 | -18.127 | 1.2 | 1.84666 / 23.78 | element 10 |
| 19 | -44.282 | 0.97 | air |  |
| 20 | 63.092 | 1.2 | 1.71258 / 55.27 | element 11 |
| 21 | 17.768 | 29.46 | air |  |
| 22 | -25.769 | 1.2 | 1.54244 / 64.64 | element 12 |
| 23 | 302855.432 | 4.5 | 1.6818 / 30.39 | element 13 |
| 24 | -25.09 | 25.18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 101.25 | mm | 0.405 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 25.178 | mm | 0.101 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.22 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
