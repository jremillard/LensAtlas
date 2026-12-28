# Camera lens, 6 elements, 1 mm, f/8.88

- lens: US7280283B1/example-6
- source: US7280283B1
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 8.88
- half_field_deg: 36.36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Endoscopic objective optical system, and
imaging system using the same". It has 6 elements with spherical surfaces only. The focal length is
1 mm at f/8.88, with a half field of 36.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 20.8169 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3575 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2914 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.2082 | air |  |
| 3 | 2.767 | 0.2082 | 1.883 / 40.76 | element 1 |
| 4 | 0.7149 | 0.1874 | air |  |
| 5 | infinity | 0.6245 | 1.883 / 40.76 |  |
| 6 | infinity | 0.4413 | 1.883 / 40.76 |  |
| 7 | infinity | 0.7619 | 1.883 / 40.76 |  |
| 8 | infinity | 0.458 | 1.883 / 40.76 |  |
| 9 | infinity | 0.0125 | air | stop |
| 10 | infinity | 0.3664 | 1.788 / 47.37 | element 2 |
| 11 | -1.3094 | 0.2914 | air |  |
| 12 | 1.4751 | 0.5412 | 1.883 / 40.76 | element 3 |
| 13 | -2.5867 | 0.2498 | 1.74077 / 27.79 | element 4 |
| 14 | 0.8277 | 0.1874 | air |  |
| 15 | infinity | 0.2498 | 1.518 / 74.6 |  |
| 16 | infinity | 0.0416 | air |  |
| 17 | 3.2145 | 0.2082 | 1.84666 / 23.78 | element 5 |
| 18 | 1.2411 | 0.6245 | 1.51633 / 64.14 | element 6 |
| 19 | -1.4459 | 0.1874 | air |  |
| 20 | infinity | 0.4205 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4163 | 1.6135 / 50.2 |  |
| 22 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.3575 deg | 0.678 | mm | 0.0136 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
