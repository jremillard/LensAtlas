# Camera lens, 5 elements, 23.29 mm, f/8

- lens: US12791839B2/example-4
- source: US12791839B2
- example: Numerical Example 4, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.29
- f_number: 8
- half_field_deg: 42.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and apparatus including
optical system". It has 5 elements with spherical surfaces only. The focal length is 23.29 mm at
f/8, with a half field of 42.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.776 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.005 | 1.09 | 1.90043 / 37.4 | element 1 |
| 2 | 9.014 | 0.68 | air |  |
| 3 | -37.33 | 0.4 | 1.8081 / 22.8 | element 2 |
| 4 | 8.07 | 0.11 | air |  |
| 5 | 11.644 | 1.38 | 2.001 / 29.1 | element 3 |
| 6 | -32.11 | 0.16 | air |  |
| 7 | infinity | 4.03 | air | stop |
| 8 | -16.915 | 1.84 | 1.7725 / 49.6 | element 4 |
| 9 | -10.041 | 4.26 | air |  |
| 10 | -9.273 | 0.85 | 1.62004 / 36.3 | element 5 |
| 11 | -14.975 | 12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.29 | mm | 0.0932 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.776 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
