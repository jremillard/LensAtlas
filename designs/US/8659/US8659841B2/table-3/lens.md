# Wide-angle lens, 6 elements, 3.22 mm, f/4.5

- lens: US8659841B2/table-3
- source: US8659841B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 4.5
- half_field_deg: 89
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Superwide-angle lens
system". It has 6 elements with spherical surfaces only. The focal length is 3.22 mm at f/4.5, with
a half field of 89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.501 | 0.88 | 1.8042 / 46.5 | element 1 |
| 2 | 7.3 | 3.93 | air |  |
| 3 | 16 | 0.88 | 1.6968 / 55.5 | element 2 |
| 4 | 4.744 | 5.51 | air |  |
| 5 | 36.168 | 7.25 | 1.80518 / 25.5 | element 3 |
| 6 | -11.006 | 1.75 | air |  |
| 7 | infinity | 2.143 | air | stop |
| 8 | -16.684 | 1.42 | 1.78472 / 25.7 | element 4 |
| 9 | 3.592 | 3.9 | 1.744 / 44.9 | element 5 |
| 10 | -14.059 | 0.1 | air |  |
| 11 | 12.803 | 2.35 | 1.6968 / 55.5 | element 6 |
| 12 | -29 | 8 | air |  |
| 13 | infinity | 1.05 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.50022 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.19 | mm | 0.0368 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
