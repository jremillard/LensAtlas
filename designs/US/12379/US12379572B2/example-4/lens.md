# Telephoto lens, 13 elements, 581.587 mm, f/6.01

- lens: US12379572B2/example-4
- source: US12379572B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 581.587
- f_number: 6.01
- half_field_deg: 1.39
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements with spherical surfaces only. The focal length is 581.587 mm at f/6.01, with a half
field of 1.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 279.84919 | 5.87 | 1.48749 / 70.44 | element 1 |
| 2 | infinity | 59.296 | air |  |
| 3 | 358.02786 | 3.644 | 1.48749 / 70.44 | element 2 |
| 4 | infinity | 62.5 | air |  |
| 5 | 111.41414 | 7.583 | 1.437 / 95.1 | element 3 |
| 6 | -466.45152 | 3.01 | 1.61293 / 36.96 | element 4 |
| 7 | 156.05625 | 25 | air |  |
| 8 | 48.53881 | 3.548 | 1.437 / 95.1 | element 5 |
| 9 | 61.41312 | 1.01 | 1.64769 / 33.84 | element 6 |
| 10 | 48.05859 | 87.128 | air |  |
| 11 | 111.80283 | 3.146 | 1.48749 / 70.44 | element 7 |
| 12 | infinity | 1.288 | air |  |
| 13 | 157.75606 | 3.664 | 1.86966 / 20.02 | element 8 |
| 14 | -78.91325 | 0.971 | 1.54814 / 45.78 | element 9 |
| 15 | 72.99165 | 3.895 | air |  |
| 16 | -84.0455 | 1.5 | 1.834 / 37.21 | element 10 |
| 17 | 139.94635 | 25 | air |  |
| 18 | 493.43235 | 3.988 | 1.84666 / 23.78 | element 11 |
| 19 | 95.2857 | 4.004 | 1.56883 / 56.36 | element 12 |
| 20 | -89.07717 | 20.908 | air |  |
| 21 | infinity | 89.143 | air | stop |
| 22 | 117.64207 | 1.344 | 1.61293 / 36.96 | element 13 |
| 23 | 140.04873 | 57.314 | air |  |
| 24 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 25 | infinity | 2.304 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 581.587 | mm | 2.33 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 61.499 | mm | 0.291 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- Table 8 prints 2ω = 3.2° but Table 11 prints ω = 1.39°; the half field follows Table 11.
