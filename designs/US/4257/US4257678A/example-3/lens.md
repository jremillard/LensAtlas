# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US4257678A/example-3
- source: US4257678A
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Wide angle photographic lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.05215 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4858 | 0.0507 | 1.48749 / 70.1 | element 1 |
| 2 | 0.3116 | 0.3595 | air |  |
| 3 | 0.8666 | 0.1153 | 1.8061 / 40.9 | element 2 |
| 4 | -0.4479 | 0.0563 | 1.59551 / 39.2 | element 3 |
| 5 | 3.584 | 0.1043 | air |  |
| 6 | -0.6011 | 0.0918 | 1.7847 / 26.2 | element 4 |
| 7 | 1.5842 | 0.0225 | air |  |
| 8 | -2.4692 | 0.08 | 1.7725 / 49.6 | element 5 |
| 9 | -0.495 | 0.0042 | air |  |
| 10 | -40.208 | 0.0676 | 1.7725 / 49.6 | element 6 |
| 11 | -1.5202 | 1.052376 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.0522 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
