# Wide-angle lens, 11 elements, 1 mm, f/2.55

- lens: US9645364B2/example-2
- source: US9645364B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 11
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
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/2.55, with a half field
of 92.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.1047 | 0.7055 | 1.90366 / 31.31 | element 1 |
| 2 | 3.4197 | 1.3197 | air |  |
| 3 | 9.2525 | 0.2864 | 1.85026 / 32.27 | element 2 |
| 4 | 2.3784 | 1.5137 | air |  |
| 5 | -8.5657 | 0.2863 | 1.618 / 63.33 | element 3 |
| 6 | 4.061 | 0.5243 | air |  |
| 7 | 22.9665 | 0.9248 | 1.51633 / 64.14 | element 4 |
| 8 | 11.2072 | 0.9183 | 1.84666 / 23.78 | element 5 |
| 9 | -11.0359 | 0.0358 | air |  |
| 10 | 6.9645 | 1.0738 | 1.834 / 37.16 | element 6 |
| 11 | -6.9645 | 0.7224 | air |  |
| 12 | -6.1731 | 0.2882 | 1.7725 / 49.6 | element 7 |
| 13 | 79.6172 | 0.8616 | air |  |
| 14 | infinity | 0.0577 | air | stop |
| 15 | 8.68 | 1.0751 | 1.437 / 95.1 | element 8 |
| 16 | -1.164 | 0.5369 | 1.84666 / 23.78 | element 9 |
| 17 | -1.8402 | 0.0716 | air |  |
| 18 | 4.0571 | 1.0204 | 1.84666 / 23.78 | element 10 |
| 19 | 1.72 | 1.0738 | 1.618 / 63.33 | element 11 |
| 20 | -17.9633 | 0.179 | air |  |
| 21 | infinity | 0.5369 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.7307 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.26 | mm | 0.00904 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
