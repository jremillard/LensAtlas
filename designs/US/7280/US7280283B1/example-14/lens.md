# Camera lens, 6 elements, 1 mm, f/9.07

- lens: US7280283B1/example-14
- source: US7280283B1
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 9.07
- half_field_deg: 34.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Endoscopic objective optical system, and
imaging system using the same". It has 6 elements with spherical surfaces only. The focal length is
1 mm at f/9.07, with a half field of 34.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 14.0174 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1525 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2803 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.2002 | air |  |
| 3 | 2.3752 | 0.2002 | 1.883 / 40.76 | element 1 |
| 4 | 0.6814 | 0.1682 | air |  |
| 5 | infinity | 0.012 | air |  |
| 6 | infinity | 2.2027 | 1.883 / 40.76 |  |
| 7 | infinity | 0.012 | air | stop |
| 8 | infinity | 0.2465 | 1.72916 / 54.68 | element 2 |
| 9 | -1.1787 | 0.2803 | air |  |
| 10 | 1.3151 | 0.5206 | 1.883 / 40.76 | element 3 |
| 11 | -1.9499 | 0.2403 | 1.74077 / 27.79 | element 4 |
| 12 | 0.723 | 0.1802 | air |  |
| 13 | infinity | 0.2403 | 1.518 / 74.6 |  |
| 14 | infinity | 0.04 | air |  |
| 15 | 3.0872 | 0.2002 | 1.92286 / 18.9 | element 5 |
| 16 | 1.0404 | 0.6007 | 1.51633 / 64.14 | element 6 |
| 17 | -1.0701 | 0.1802 | air |  |
| 18 | infinity | 0.4045 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4005 | 1.6135 / 50.2 |  |
| 20 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.1525 deg | 0.652 | mm | 0.013 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
