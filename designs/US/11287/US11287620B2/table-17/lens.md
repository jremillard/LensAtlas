# Camera lens, 20 elements, 72.08 mm, f/4.6

- lens: US11287620B2/table-17
- source: US11287620B2
- example: Table 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.08
- f_number: 4.6
- half_field_deg: 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 20 elements with spherical surfaces only. The focal length is 72.08 mm at f/4.6,
with a half field of 16.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.884 | 5.4 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 109.398 | 1.95 | 1.738 / 32.3 | element 2 |
| 4 | 58.845 | 8.1 | 1.53775 / 74.7 | element 3 |
| 5 | 1249.592 | 2.95 | air |  |
| 6 | 81.455 | 5.59 | 1.5941 / 60.5 | element 4 |
| 7 | -121.229 | 1.38 | 1.90366 / 31.3 | element 5 |
| 8 | -288.457 | 2 | air |  |
| 9 | -322.128 | 1 | 1.755 / 52.3 | element 6 |
| 10 | 26.652 | 1.4 | air |  |
| 11 | 25.806 | 2.4 | 1.84666 / 23.8 | element 7 |
| 12 | 42.918 | 12.709 | air |  |
| 13 | -58.813 | 1 | 1.61997 / 63.9 | element 8 |
| 14 | -296.883 | 1.3 | air |  |
| 15 | -187.864 | 1 | 1.804 / 46.5 | element 9 |
| 16 | 24.516 | 4.1 | 1.8 / 29.9 | element 10 |
| 17 | 540.867 | 1.5 | air |  |
| 18 | -70.35 | 1 | 1.883 / 40.8 | element 11 |
| 19 | -1156.493 | 23.262 | air |  |
| 20 | infinity | 2 | air | stop |
| 21 | 513.556 | 2.93 | 1.755 / 52.3 | element 12 |
| 22 | -57.197 | 0.2 | air |  |
| 23 | 34.94 | 5.17 | 1.497 / 81.6 | element 13 |
| 24 | -52.55 | 1.2 | 1.90366 / 31.3 | element 14 |
| 25 | 421.282 | 21.661 | air |  |
| 26 | 118.288 | 1.2 | 2.001 / 29.1 | element 15 |
| 27 | 39.474 | 4.5 | 1.48749 / 70.2 | element 16 |
| 28 | -86.85 | 0.2 | air |  |
| 29 | 58.198 | 2.5 | 1.85883 / 30 | element 17 |
| 30 | 906.824 | 5.059 | air |  |
| 31 | 702.226 | 2.2 | 1.8081 / 22.8 | element 18 |
| 32 | -52.353 | 1 | 1.6727 / 32.1 | element 19 |
| 33 | 59.484 | 27.189 | air |  |
| 34 | -25.672 | 1.2 | 1.48749 / 70.2 | element 20 |
| 35 | -39.726 | 36.538 | air |  |
| 36 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 37 | infinity | 0.99745 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.08 | mm | 0.288 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 38.53 | mm | 0.154 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.9 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
