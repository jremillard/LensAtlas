# Camera lens, 9 elements, 40 mm, f/2.89

- lens: US9007703B2/table-1
- source: US9007703B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.89
- half_field_deg: 20.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 9 elements with spherical surfaces
only. The focal length is 40 mm at f/2.89, with a half field of 20.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.479 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.6938 | 3.5 | 1.743997 / 44.79 | element 1 |
| 2 | -216.223 | 1.5 | 1.51633 / 64.14 | element 2 |
| 3 | 13.129 | 12.5 | air |  |
| 4 | 34.1159 | 6.1 | 1.699998 / 48.08 | element 3 |
| 5 | -14.9811 | 1.5 | 1.581439 / 40.75 | element 4 |
| 6 | 265.8581 | 2.5 | air |  |
| 7 | infinity | 7.2 | air | stop |
| 8 | -33.7748 | 1.4 | 1.740769 / 27.79 | element 5 |
| 9 | 41.5423 | 1.7 | air |  |
| 10 | -60.0662 | 3.3 | 1.651597 / 58.55 | element 6 |
| 11 | -26.1423 | 0.2 | air |  |
| 12 | 54.7001 | 3.9 | 1.740999 / 52.64 | element 7 |
| 13 | -34.9008 | 1.2 | air |  |
| 14 | 229.2568 | 1.6 | 1.772499 / 49.6 | element 8 |
| 15 | 37.7106 | 1 | air |  |
| 16 | 70.8279 | 3.6 | 1.548141 / 45.78 | element 9 |
| 17 | -91.4184 | 39.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.818 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.479 deg | 15 | mm | 0.3 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
