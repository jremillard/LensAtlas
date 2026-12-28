# Camera lens, 9 elements, 50 mm, f/2.83

- lens: US9007703B2/example-4
- source: US9007703B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 2.83
- half_field_deg: 16.59
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 9 elements with spherical surfaces
only. The focal length is 50 mm at f/2.83, with a half field of 16.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.591 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.0919 | 3.4 | 1.805181 / 25.42 | element 1 |
| 2 | 78.2611 | 0.8 | air |  |
| 3 | 84.8565 | 1.9 | 1.698947 / 30.13 | element 2 |
| 4 | 18.143 | 14.2 | air |  |
| 5 | 25.7196 | 7 | 1.743997 / 44.79 | element 3 |
| 6 | -26.0123 | 1.5 | 1.581439 / 40.75 | element 4 |
| 7 | -1407.43 | 2.404 | air |  |
| 8 | infinity | 7.2 | air | stop |
| 9 | -22.7294 | 1.4 | 1.72825 / 28.46 | element 5 |
| 10 | 31.5074 | 2 | air |  |
| 11 | -38.9885 | 3.1 | 1.620411 / 60.29 | element 6 |
| 12 | -22.728 | 0.2 | air |  |
| 13 | 47.0519 | 3.7 | 1.693495 / 50.81 | element 7 |
| 14 | -33.123 | 1.1 | air |  |
| 15 | -190.248 | 1.6 | 1.743997 / 44.79 | element 8 |
| 16 | 26.9892 | 0.8 | air |  |
| 17 | 28.9798 | 4.7 | 1.581439 / 40.75 | element 9 |
| 18 | -86.9708 | 38.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.5 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.591 deg | 15 | mm | 0.3 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
