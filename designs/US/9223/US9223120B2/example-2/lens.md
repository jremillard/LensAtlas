# Telephoto lens, 12 elements, 1 mm, f/2.65

- lens: US9223120B2/example-2
- source: US9223120B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.65
- half_field_deg: 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 1 mm at f/2.65, with a half field
of 5.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.483355 | 0.03612 | 1.51633 / 64.14 | element 1 |
| 2 | -0.951447 | 0.02216 | air |  |
| 3 | 0.911994 | 0.04845 | 1.497 / 81.54 | element 2 |
| 4 | -0.862875 | 0.01394 | air |  |
| 5 | -0.758797 | 0.01143 | 1.7725 / 49.6 | element 3 |
| 6 | 2.358861 | 0.00057 | air |  |
| 7 | 0.376329 | 0.04778 | 1.497 / 81.54 | element 4 |
| 8 | 4.080145 | 0.0954 | air |  |
| 9 | -0.755944 | 0.01593 | 1.48749 / 70.23 | element 5 |
| 10 | 0.399307 | 0.07083 | 1.497 / 81.54 | element 6 |
| 11 | -0.705602 | 0.02391 | air |  |
| 12 | 5.467318 | 0.00845 | 1.51823 / 58.9 | element 7 |
| 13 | 0.25668 | 0.06728 | air |  |
| 14 | infinity | 0.12233 | air | stop |
| 15 | 0.357695 | 0.02856 | 1.43875 / 94.93 | element 8 |
| 16 | -4.331607 | 0.02281 | air |  |
| 17 | -3.181219 | 0.0795 | 1.834 / 37.16 | element 9 |
| 18 | -0.523861 | 0.04279 | air |  |
| 19 | -0.346828 | 0.02805 | 1.51742 / 52.43 | element 10 |
| 20 | 0.206569 | 0.0933 | air |  |
| 21 | 0.462404 | 0.06355 | 1.6968 / 55.53 | element 11 |
| 22 | -0.186855 | 0.02857 | 1.54814 / 45.79 | element 12 |
| 23 | 2147.483648 | 0.05713 | air |  |
| 24 | infinity | 0.01314 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.16742 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
