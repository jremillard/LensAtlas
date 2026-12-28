# Telephoto lens, 12 elements, 145.61 mm, f/8.25

- lens: US12601898B2/example-5
- source: US12601898B2
- example: Example 5, TABLE-US-00014 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 145.61
- f_number: 8.25
- half_field_deg: 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 145.61 mm at f/8.25, with a half
field of 10.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.8926 | 1.5145 | 1.91082 / 35.25 | element 1 |
| 2 | 123.9441 | 0.0999 | air |  |
| 3 | 19.8428 | 3.7927 | 1.497 / 81.54 | element 2 |
| 4 | 142.0566 | 1.2131 | air |  |
| 5 | -53.7057 | 1.5002 | 1.72916 / 54.68 | element 3 |
| 6 | 58.1737 | 2.569 | 1.54814 / 45.78 | element 4 |
| 7 | -41.2893 | 0.1346 | air |  |
| 8 | 40.5119 | 1.5834 | 1.91082 / 35.25 | element 5 |
| 9 | 13.8266 | 3.1481 | 1.497 / 81.54 | element 6 |
| 10 | 116.2065 | 1.5005 | air |  |
| 11 | infinity | 1.8592 | air | stop |
| 12 | 33.1473 | 4.7492 | 1.703 / 52.38 | element 7 |
| 13 | 21.2486 | 8.9229 | air |  |
| 14 | -124.2948 | 1.5001 | 1.7725 / 49.61 | element 8 |
| 15 | 28.9818 | 1.6142 | air |  |
| 16 | 20.9913 | 3.7527 | 1.60342 / 38.03 | element 9 |
| 17 | -13.9523 | 1.5002 | 1.72916 / 54.68 | element 10 |
| 18 | 44.696 | 10.9657 | air |  |
| 19 | 62.5055 | 3.5148 | 1.84667 / 23.79 | element 11 |
| 20 | -79.2801 | 3.8686 | air |  |
| 21 | -31.3257 | 1.4001 | 1.94595 / 17.98 | element 12 |
| 22 | -82.0545 | 35.6132 | air |  |
| 23 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 24 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 145.61 | mm | 0.582 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.4 deg | 27.35 | mm | 0.547 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
