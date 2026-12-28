# Camera lens, 9 elements, 45 mm, f/2.89

- lens: US9007703B2/example-3
- source: US9007703B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- f_number: 2.89
- half_field_deg: 18.46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 9 elements with spherical surfaces
only. The focal length is 45 mm at f/2.89, with a half field of 18.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.456 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.8272 | 3.4 | 1.805181 / 25.42 | element 1 |
| 2 | -1179.92 | 0.8 | air |  |
| 3 | -155.456 | 1.9 | 1.698947 / 30.13 | element 2 |
| 4 | 16.7393 | 13 | air |  |
| 5 | 30.1013 | 6.1 | 1.743997 / 44.79 | element 3 |
| 6 | -21.1253 | 1.5 | 1.581439 / 40.75 | element 4 |
| 7 | -84.6331 | 2.406 | air |  |
| 8 | infinity | 7.2 | air | stop |
| 9 | -21.7172 | 1.4 | 1.740769 / 27.79 | element 5 |
| 10 | 41.7635 | 2 | air |  |
| 11 | -37.1989 | 3.3 | 1.651597 / 58.55 | element 6 |
| 12 | -22.6795 | 0.2 | air |  |
| 13 | 74.3167 | 3.9 | 1.740999 / 52.64 | element 7 |
| 14 | -32.1787 | 1.102 | air |  |
| 15 | 290.1463 | 1.6 | 1.772499 / 49.6 | element 8 |
| 16 | 25.4736 | 0.8 | air |  |
| 17 | 26.4901 | 3.8 | 1.548141 / 45.78 | element 9 |
| 18 | -153.888 | 38.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.5 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.456 deg | 15 | mm | 0.3 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
