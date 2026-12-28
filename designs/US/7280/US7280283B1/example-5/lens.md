# Camera lens, 7 elements, 1 mm, f/7.92

- lens: US7280283B1/example-5
- source: US7280283B1
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.92
- half_field_deg: 34.51
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Endoscopic objective optical system, and
imaging system using the same". It has 7 elements with spherical surfaces only. The focal length is
1 mm at f/7.92, with a half field of 34.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 14.9395 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.508 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2988 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.2134 | air |  |
| 3 | 4.542 | 0.1921 | 1.883 / 40.76 | element 1 |
| 4 | 0.8204 | 0.1921 | air |  |
| 5 | infinity | 0.7022 | 1.883 / 40.76 |  |
| 6 | infinity | 0.493 | 1.883 / 40.76 |  |
| 7 | infinity | 0.8537 | 1.883 / 40.76 |  |
| 8 | infinity | 0.5122 | 1.883 / 40.76 |  |
| 9 | infinity | 0.0128 | air | stop |
| 10 | infinity | 0.4695 | 1.72916 / 54.68 | element 2 |
| 11 | -1.7253 | 0.2988 | air |  |
| 12 | 1.6404 | 0.5976 | 1.883 / 40.76 | element 3 |
| 13 | infinity | 0.2134 | air |  |
| 14 | -1.5832 | 0.6701 | 1.7552 / 27.51 | element 4 |
| 15 | 1.5832 | 0.1067 | air |  |
| 16 | infinity | 0.5976 | 1.883 / 40.76 | element 5 |
| 17 | -1.6404 | 0.0427 | air |  |
| 18 | 2.4889 | 0.2134 | 1.84666 / 23.78 | element 6 |
| 19 | 1.0321 | 0.636 | 1.48749 / 70.23 | element 7 |
| 20 | -2.8462 | 0.222 | air |  |
| 21 | infinity | 0.6829 | 1.514 / 75 |  |
| 22 | infinity | 0.0085 | 1.51 / 63 |  |
| 23 | infinity | 0.2134 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.0128 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.508 deg | 0.643 | mm | 0.0129 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
