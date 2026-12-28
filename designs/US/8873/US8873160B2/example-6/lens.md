# Telephoto lens, 13 elements, 59.75 mm, f/3.34

- lens: US8873160B2/example-6
- source: US8873160B2
- example: Example 6, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.75
- f_number: 3.34
- half_field_deg: 10.61
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is
59.75 mm at f/3.34, with a half field of 10.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.605 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -384.561 | 4.5 | 1.6696 / 32.12 | element 1 |
| 2 | -41.352 | 0.1 | air |  |
| 3 | 50.72 | 3.59 | 1.64418 / 58.12 | element 2 |
| 4 | -231.483 | 1.3 | air |  |
| 5 | -42.09 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | -1306.032 | 0.1 | air |  |
| 7 | 24.583 | 4.06 | 1.48801 / 70.2 | element 4 |
| 8 | -75.294 | 0.14 | air |  |
| 9 | -60.714 | 1.2 | 1.73719 / 53.62 | element 5 |
| 10 | 15.727 | 3.02 | air |  |
| 11 | -40.972 | 1.2 | 1.64522 / 33.44 | element 6 |
| 12 | 15.858 | 3.07 | 1.85923 / 28.25 | element 7 |
| 13 | -58.365 | 6.24 | air |  |
| 14 | infinity | 6.06 | air | stop |
| 15 | 86.122 | 2.96 | 1.48824 / 70.17 | element 8 |
| 16 | -43.966 | 0.1 | air |  |
| 17 | 196.25 | 4 | 1.68207 / 56.44 | element 9 |
| 18 | -16.094 | 1.2 | 1.84666 / 23.78 | element 10 |
| 19 | -34.37 | 4.05 | air |  |
| 20 | 42.804 | 1.2 | 1.55281 / 63.79 | element 11 |
| 21 | 14.435 | 23.74 | air |  |
| 22 | -25.188 | 1.2 | 1.50883 / 67.82 | element 12 |
| 23 | 57.077 | 4.5 | 1.76703 / 48.11 | element 13 |
| 24 | -26.093 | 21.45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.75 | mm | 0.239 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 21.447 | mm | 0.0858 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.605 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
