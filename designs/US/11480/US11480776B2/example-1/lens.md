# Zoom lens, 13 elements, 8.1 to 15.01 mm, f/4.1

- lens: US11480776B2/example-1
- source: US11480776B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 15.01
- f_number: 4.1
- half_field_deg: 90.14 to 90.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus having the
same". It has 13 elements with spherical surfaces only. The focal length is 8.1 to 15.01 mm at
f/4.1, with a half field of 90.14 to 90.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d18 | d25 |
|---|---|---|---|---|---|---|
| 1 | 8.1 | 4.1 | 90.14 | 30.21 | 6.14 | 11.78 |
| 2 | 12.51 | 4.1 | 90.45 | 10.77 | 4.56 | 20.27 |
| 3 | 15.01 | 4.1 | 90.39 | 4.99 | 4.41 | 24.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.116 | 2.5 | 1.76385 / 48.5 | element 1 |
| 2 | 14.876 | 16.64 | air |  |
| 3 | -92.951 | 1.35 | 1.53775 / 74.7 | element 2 |
| 4 | 25.72 | 5.46 | air |  |
| 5 | -62.493 | 1.2 | 1.883 / 40.8 | element 3 |
| 6 | 49.394 | 0.24 | air |  |
| 7 | 32.654 | 5.53 | 1.85025 / 30.1 | element 4 |
| 8 | -67.052 | d8 | air |  |
| 9 | infinity | 1 | air |  |
| 10 | 60.17 | 2.1 | 1.48749 / 70.2 | element 5 |
| 11 | -179.76 | 0.2 | air |  |
| 12 | 18.726 | 1 | 1.95375 / 32.3 | element 6 |
| 13 | 12.14 | 4.15 | 1.51742 / 52.4 | element 7 |
| 14 | 112.245 | 2.5 | air |  |
| 15 | infinity | 7.69 | air | stop |
| 16 | 202.105 | 0.9 | 1.673 / 38.3 | element 8 |
| 17 | 13.616 | 5.39 | 1.76385 / 48.5 | element 9 |
| 18 | -483.548 | d18 | air |  |
| 19 | 40.721 | 5.2 | 1.437 / 95.1 | element 10 |
| 20 | -55.177 | 0.3 | air |  |
| 21 | 104.194 | 7.53 | 1.437 / 95.1 | element 11 |
| 22 | -17.208 | 1.2 | 1.883 / 40.8 | element 12 |
| 23 | -33.706 | 2.13 | air |  |
| 24 | -19.687 | 1.4 | 2.001 / 29.1 | element 13 |
| 25 | -27.835 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.78 | mm | 0.0471 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.51 | mm | 0.05 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.27 | mm | 0.0811 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 15.01 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.66 | mm | 0.0986 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 11.5 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 18 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 21.6 mm at position 3: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
