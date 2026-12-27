# Wide-angle lens, 5 elements, 1 mm, f/7.1

- lens: US8767307B2/table-8
- source: US8767307B2
- example: Table 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.1
- half_field_deg: 62.6
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 5 elements with spherical surfaces only. The focal length is 1 mm at f/7.1, with a half field of
62.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0486 | air | stop |
| 2 | -0.5113 | 0.3505 | 1.53336 / 56 | element 1 |
| 3 | -0.4118 | 0.0182 | air |  |
| 4 | -6.4926 | 0.4172 | 1.53336 / 56 | element 2 |
| 5 | 9.6467 | 0.0182 | air |  |
| 6 | 1.455 | 0.1215 | 1.93429 / 18.9 | element 3 |
| 7 | 1.0228 | 0.9176 | 1.73234 / 54.68 | element 4 |
| 8 | -3.4882 | 0.0182 | air |  |
| 9 | 2.9102 | 0.2005 | 1.53336 / 56 | element 5 |
| 10 | 1.8246 | 0.1994 | air |  |
| 11 | infinity | 0.3645 | 1.51825 / 64.14 |  |
| 12 | infinity | 0.0607 | air |  |
| 13 | infinity | -0.114293 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 62.6 deg | 0.799 | mm | 0.016 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.745594). The patent means something else, or the number was misread.
