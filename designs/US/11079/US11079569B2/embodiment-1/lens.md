# Camera lens, 5 elements, 3.126 mm, f/1.96

- lens: US11079569B2/embodiment-1
- source: US11079569B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.126
- f_number: 1.96
- half_field_deg: 65.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly". It
has 5 elements with spherical surfaces only. The focal length is 3.126 mm at f/1.96.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.071 | 0.4 | 1.64 / 67.5 | element 1 |
| 2 | 2.707 | 5.198 | air |  |
| 3 | infinity | -0.027 | air | stop |
| 4 | 29.131 | 0.702 | 1.77 / 49.6 | element 2 |
| 5 | -15.118 | 2.361 | air |  |
| 6 | -56.593 | 0.841 | 1.86 / 37.6 | element 3 |
| 7 | -7.798 | 0.1 | air |  |
| 8 | 8.539 | 2.373 | 1.62 / 63.4 | element 4 |
| 9 | -4.558 | 0.401 | 2.01 / 17 | element 5 |
| 10 | -12.555 | 4.913 | air |  |
| 11 | infinity | 0.4 | 1.52 / 54.5 |  |
| 12 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.126 | mm | 0.0125 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
