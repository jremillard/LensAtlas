# Camera lens, 6 elements, 18.441 mm, f/1.98

- lens: US12782696B2/example-1
- source: US12782696B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.441
- f_number: 1.98
- half_field_deg: 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Optical system, imaging device, and moving body".
It has 6 elements with spherical surfaces only. The focal length is 18.441 mm at f/1.98, with a half
field of 13.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.604 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8115 | 1.163 | 1.7625 / 51.9 | element 1 |
| 2 | 34.7231 | 0.1 | air |  |
| 3 | 9.3481 | 1.41 | 1.497 / 81.61 | element 2 |
| 4 | 22.7879 | 0.17 | air |  |
| 5 | 6.771 | 1.688 | 1.497 / 81.61 | element 3 |
| 6 | 18.0838 | 0.657 | air |  |
| 7 | 34.5707 | 0.49 | 1.90366 / 31.31 | element 4 |
| 8 | 4.548 | 1.666 | air |  |
| 9 | infinity | 4.115 | air | stop |
| 10 | 14.2002 | 2.24 | 1.75666 / 43.3 | element 5 |
| 11 | -9.6258 | 2.195 | air |  |
| 12 | -7.7717 | 0.52 | 1.8061 / 33.27 | element 6 |
| 13 | -63.4644 | 2.641 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.006 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.441 | mm | 0.0738 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.604 deg | 4.5 | mm | 0.09 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
