# Telephoto lens, 13 elements, 59.76 mm, f/3.52

- lens: US8873160B2/example-7
- source: US8873160B2
- example: Example 7, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.76
- f_number: 3.52
- half_field_deg: 10.67
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is
59.76 mm at f/3.52, with a half field of 10.67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.67 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -133.266 | 4.5 | 1.68542 / 43.61 | element 1 |
| 2 | -33.934 | 0.1 | air |  |
| 3 | 50.701 | 3.59 | 1.64858 / 57.91 | element 2 |
| 4 | -133.433 | 1.3 | air |  |
| 5 | -32.534 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | -159.283 | 0.1 | air |  |
| 7 | 33.63 | 4.06 | 1.488 / 70.2 | element 4 |
| 8 | -43.171 | 0.46 | air |  |
| 9 | -32.752 | 1.2 | 1.77033 / 49.87 | element 5 |
| 10 | 19.603 | 3.02 | air |  |
| 11 | -23.392 | 1.2 | 1.65686 / 46.71 | element 6 |
| 12 | 19.637 | 3.07 | 1.85035 / 31.61 | element 7 |
| 13 | -26.582 | 8.11 | air |  |
| 14 | infinity | 3.33 | air | stop |
| 15 | 318.449 | 2.96 | 1.488 / 70.2 | element 8 |
| 16 | -35.608 | 0.1 | air |  |
| 17 | -1399.57 | 4 | 1.68119 / 56.47 | element 9 |
| 18 | -14.673 | 1.2 | 1.84667 / 23.78 | element 10 |
| 19 | -30.191 | 1.33 | air |  |
| 20 | 25.206 | 1.2 | 1.48802 / 70.2 | element 11 |
| 21 | 13.335 | 30.91 | air |  |
| 22 | -32.526 | 1.2 | 1.62882 / 58.89 | element 12 |
| 23 | 62.237 | 4.5 | 1.5559 / 44.92 | element 13 |
| 24 | -19.977 | 17.54 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.76 | mm | 0.239 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.535 | mm | 0.0701 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.67 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
