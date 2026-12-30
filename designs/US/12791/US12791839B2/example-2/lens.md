# Camera lens, 5 elements, 23.29 mm, f/8

- lens: US12791839B2/example-2
- source: US12791839B2
- example: Numerical Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.29
- f_number: 8
- half_field_deg: 42.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and apparatus including
optical system". It has 5 elements and 2 aspheric surfaces. The focal length is 23.29 mm at f/8,
with a half field of 42.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.834 | 1.02 | 1.51742 / 52.4 | element 1, asphere |
| 2 | -25.826 | 0.06 | air | asphere |
| 3 | infinity | 0.47 | air | stop |
| 4 | -7.218 | 0.4 | 1.7888 / 28.4 | element 2 |
| 5 | 47.558 | 0.3 | air |  |
| 6 | -30.165 | 1.15 | 1.90043 / 37.4 | element 3 |
| 7 | -9.008 | 1.62 | air |  |
| 8 | -25.232 | 1.77 | 1.8707 / 40.7 | element 4 |
| 9 | -9.587 | 6.38 | air |  |
| 10 | -8.488 | 0.85 | 1.8515 / 40.8 | element 5 |
| 11 | -20.683 | 12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.10643E-04 | -2.30262E-08 | -2.9055E-09 |
| 2 | 0 | 1.79791E-04 | -5.25593E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.29 | mm | 0.0932 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.77 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
