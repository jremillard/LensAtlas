# Telephoto lens, 13 elements, 53.78 mm, f/2.98

- lens: US8873160B2/example-4
- source: US8873160B2
- example: Example 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.78
- f_number: 2.98
- half_field_deg: 11.59
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is
53.78 mm at f/2.98, with a half field of 11.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -246.883 | 4.5 | 1.64481 / 58.09 | element 1 |
| 2 | -37.38 | 0.1 | air |  |
| 3 | 91.646 | 3.59 | 1.61028 / 36.6 | element 2 |
| 4 | -88.866 | 1.3 | air |  |
| 5 | -33.24 | 1.6 | 1.88229 / 40.23 | element 3 |
| 6 | -147.073 | 0.1 | air |  |
| 7 | 35.024 | 4.06 | 1.48802 / 70.2 | element 4 |
| 8 | -66.541 | 3.88 | air |  |
| 9 | -36.257 | 1.2 | 1.74337 / 52.85 | element 5 |
| 10 | 22.083 | 3.02 | air |  |
| 11 | -23.196 | 1.2 | 1.64503 / 33.33 | element 6 |
| 12 | 24.38 | 3.07 | 1.86047 / 37.55 | element 7 |
| 13 | -24.723 | 8.12 | air |  |
| 14 | infinity | 6.07 | air | stop |
| 15 | 79.949 | 2.96 | 1.54697 / 64.26 | element 8 |
| 16 | -68.497 | 0.1 | air |  |
| 17 | 45.502 | 4 | 1.69132 / 56.07 | element 9 |
| 18 | -18.417 | 1.2 | 1.85542 / 26.55 | element 10 |
| 19 | -48.342 | 0.1 | air |  |
| 20 | 45.054 | 1.2 | 1.60101 / 60.46 | element 11 |
| 21 | 14.197 | 26.85 | air |  |
| 22 | -36.412 | 1.2 | 1.50083 / 62.79 | element 12 |
| 23 | 40 | 4.5 | 1.883 / 40.77 | element 13 |
| 24 | -37.873 | 14.92 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.78 | mm | 0.215 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.922 | mm | 0.0597 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.59 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
