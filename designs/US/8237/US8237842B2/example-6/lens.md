# Wide-angle lens, 6 elements, 10 mm, f/2

- lens: US8237842B2/example-6
- source: US8237842B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus
equipped therewith". It has 6 elements with spherical surfaces only. The focal length is 10 mm at
f/2, with a half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.29116 | 5.21748 | 1.788074 / 46.571 | element 1 |
| 2 | 15.65243 | 14.89999 | air |  |
| 3 | 78.71576 | 4.3479 | 1.508385 / 64.14 | element 2 |
| 4 | 12.92904 | 6.86592 | air |  |
| 5 | 36.3369 | 16.81893 | 1.817226 / 23.778 | element 3 |
| 6 | -36.3369 | 0.43479 | air |  |
| 7 | infinity | 2.17395 | air | stop |
| 8 | infinity | 4.3479 | 1.817226 / 23.778 | element 4 |
| 9 | 13.60496 | 13.41992 | 1.684734 / 55.535 | element 5 |
| 10 | -30.06466 | 0.86958 | air |  |
| 11 | 39.66773 | 8.69579 | 1.788074 / 46.571 | element 6 |
| 12 | infinity | 19.73552 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.0 deg | 12.48 | mm | 0.25 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
