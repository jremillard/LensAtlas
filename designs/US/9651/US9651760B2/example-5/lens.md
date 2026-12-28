# Telephoto lens, 13 elements, 100 mm, f/1.94

- lens: US9651760B2/example-5
- source: US9651760B2
- example: Example 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.94
- half_field_deg: 5.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements with spherical surfaces only. The focal length is 100 mm at f/1.94, with a half
field of 5.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 383.0355 | 3.611 | 1.48749 / 70.24 | element 1 |
| 2 | -310.9583 | 0.0556 | air |  |
| 3 | 76.4886 | 6.7446 | 1.48749 / 70.24 | element 2 |
| 4 | 499.1253 | 0.393 | air |  |
| 5 | 58.9244 | 8.6694 | 1.497 / 81.54 | element 3 |
| 6 | -169.4609 | 2.7778 | 1.788 / 47.37 | element 4 |
| 7 | 98.3216 | 1.334 | air |  |
| 8 | 50.7202 | 2.7833 | 1.788 / 47.37 | element 5 |
| 9 | 32.5176 | 8.3335 | 1.497 / 81.54 | element 6 |
| 10 | -1421.9893 | 5.59 | air |  |
| 11 | -190.1831 | 5.187 | 1.92286 / 18.9 | element 7 |
| 12 | -113.8834 | 4.4052 | 1.48749 / 70.24 | element 8 |
| 13 | 31.9482 | 11.76 | air |  |
| 14 | infinity | 0.7945 | air | stop |
| 15 | 34.6333 | 2.2281 | 1.883 / 40.76 | element 9 |
| 16 | 25.8206 | 6.1211 | 1.59522 / 67.73 | element 10 |
| 17 | -92.5123 | 2.1111 | air |  |
| 18 | 81.4665 | 8.1521 | 1.84666 / 23.88 | element 11 |
| 19 | 122.508 | 3.9411 | 1.744 / 44.79 | element 12 |
| 20 | 16.6545 | 8.3335 | air |  |
| 21 | 19.91 | 7.8228 | 1.497 / 81.54 | element 13 |
| 22 | 38.0541 | 12.6446 | air |  |
| 23 | infinity | 1.1111 | 1.51633 / 64.14 |  |
| 24 | infinity | 3.3971 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
