# Wide-angle lens, 10 elements, 1 mm, f/2.55

- lens: US9645364B2/example-3
- source: US9645364B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.55
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2.55, with a half field
of 92.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.715 | 0.5788 | 1.90366 / 31.31 | element 1 |
| 2 | 3.5608 | 1.3343 | air |  |
| 3 | 8.8901 | 0.2861 | 1.85026 / 32.27 | element 2 |
| 4 | 2.465 | 1.6807 | air |  |
| 5 | -6.3968 | 0.371 | 1.618 / 63.33 | element 3 |
| 6 | 4.1489 | 1.0731 | air |  |
| 7 | 16.2728 | 1.4308 | 1.80518 / 25.42 | element 4 |
| 8 | -8.7085 | 0.0361 | air |  |
| 9 | 7.6986 | 1.0062 | 1.8061 / 40.93 | element 5 |
| 10 | -7.6986 | 0.9406 | air |  |
| 11 | -5.3978 | 0.5364 | 1.6968 / 55.53 | element 6 |
| 12 | 25.4152 | 0.6392 | air |  |
| 13 | infinity | 0.0358 | air | stop |
| 14 | 5.0061 | 1.1868 | 1.437 / 95.1 | element 7 |
| 15 | -1.4716 | 0.0358 | air |  |
| 16 | -1.4143 | 0.5365 | 1.84666 / 23.78 | element 8 |
| 17 | -2.1751 | 0.0715 | air |  |
| 18 | 4.3163 | 0.9548 | 1.84666 / 23.78 | element 9 |
| 19 | 1.767 | 1.0731 | 1.618 / 63.33 | element 10 |
| 20 | -9.6984 | 0.1788 | air |  |
| 21 | infinity | 0.5365 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.8807 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.41 | mm | 0.00964 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
