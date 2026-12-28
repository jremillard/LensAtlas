# Camera lens, 6 elements, 1 mm, f/8.93

- lens: US7280283B1/example-3
- source: US7280283B1
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 8.93
- half_field_deg: 36.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Endoscopic objective optical system, and
imaging system using the same". It has 6 elements with spherical surfaces only. The focal length is
1 mm at f/8.93, with a half field of 36.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 14.5912 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3925 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2918 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.2084 | air |  |
| 3 | 2.7707 | 0.2084 | 1.883 / 40.76 | element 1 |
| 4 | 0.7158 | 0.1751 | air |  |
| 5 | infinity | 0.0125 | air |  |
| 6 | infinity | 2.2929 | 1.883 / 40.76 |  |
| 7 | infinity | 0.0125 | air | stop |
| 8 | infinity | 0.3669 | 1.788 / 47.37 | element 2 |
| 9 | -1.3111 | 0.2918 | air |  |
| 10 | 1.477 | 0.542 | 1.883 / 40.76 | element 3 |
| 11 | -2.5901 | 0.2501 | 1.74077 / 27.79 | element 4 |
| 12 | 0.8288 | 0.1876 | air |  |
| 13 | infinity | 0.2501 | 1.518 / 74.6 |  |
| 14 | infinity | 0.0417 | air |  |
| 15 | 3.2188 | 0.2084 | 1.84666 / 23.78 | element 5 |
| 16 | 1.2428 | 0.6253 | 1.51633 / 64.14 | element 6 |
| 17 | -1.4479 | 0.1876 | air |  |
| 18 | infinity | 0.4211 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4169 | 1.6135 / 50.2 |  |
| 20 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.3925 deg | 0.679 | mm | 0.0136 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
