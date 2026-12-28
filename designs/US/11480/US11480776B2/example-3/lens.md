# Zoom lens, 11 elements, 8.1 to 14.9 mm, f/4.1

- lens: US11480776B2/example-3
- source: US11480776B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 14.9
- f_number: 4.1
- half_field_deg: 91.88 to 90.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus having the
same". It has 11 elements with spherical surfaces only. The focal length is 8.1 to 14.9 mm at f/4.1,
with a half field of 91.88 to 90.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 8.1 | 4.1 | 91.88 | 25.51 | 4.8 | 13.32 |
| 2 | 11.12 | 4.1 | 90.77 | 12.33 | 4.85 | 17.61 |
| 3 | 14.9 | 4.1 | 90.31 | 3.31 | 4.77 | 23.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.873 | 2.5 | 1.76385 / 48.5 | element 1 |
| 2 | 14.974 | 13.68 | air |  |
| 3 | -230.641 | 1.35 | 1.53775 / 74.7 | element 2 |
| 4 | 22.011 | 4.85 | air |  |
| 5 | -68.215 | 1.2 | 1.883 / 40.8 | element 3 |
| 6 | 67.659 | 0.24 | air |  |
| 7 | 32.48 | 4.86 | 1.7888 / 28.4 | element 4 |
| 8 | -72.841 | d8 | air |  |
| 9 | infinity | 1 | air |  |
| 10 | 18.484 | 1 | 1.95375 / 32.3 | element 5 |
| 11 | 10.327 | 4.7 | 1.61772 / 49.8 | element 6 |
| 12 | -156.686 | 2.5 | air |  |
| 13 | infinity | 6.15 | air | stop |
| 14 | 194.627 | 0.9 | 1.673 / 38.1 | element 7 |
| 15 | 11.192 | 4.23 | 1.76385 / 48.5 | element 8 |
| 16 | -209.302 | d16 | air |  |
| 17 | 49.01 | 4.2 | 1.43875 / 94.7 | element 9 |
| 18 | -31.263 | 0.8 | air |  |
| 19 | 306.566 | 3.91 | 1.43875 / 94.7 | element 10 |
| 20 | -26.719 | 2.06 | air |  |
| 21 | -14.575 | 1.4 | 2.001 / 29.1 | element 11 |
| 22 | -30.176 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.32 | mm | 0.0533 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.12 | mm | 0.0445 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.61 | mm | 0.0704 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 14.9 | mm | 0.0596 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.08 | mm | 0.0923 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 11.5 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 16 mm at position 2: a field angle of 90 degrees or more can not be set up as an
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
