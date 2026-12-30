# Camera lens, 4 elements, 5.54 mm, f/2.82

- lens: US7230775B2/example-3
- source: US7230775B2
- example: Example 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 2.82
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Electronic imaging system". It has 4 elements
with spherical surfaces only. The focal length is 5.54 mm at f/2.82, with a half field of 23.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.559 | 2.177 | 1.7725 / 49.6 | element 1 |
| 2 | 2.542 | 2.698 | air |  |
| 3 | 328.8 | 1.516 | 1.62004 / 36.26 | element 2 |
| 4 | -5.193 | 1.954 | air |  |
| 5 | infinity | 1 | 1.49782 / 66.83 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 15.038 | 0.6 | 1.84666 / 23.78 | element 3 |
| 9 | 3.494 | 0.4 | air |  |
| 10 | 5.095 | 1.54 | 1.67003 / 47.23 | element 4 |
| 11 | -4.329 | 7.616167 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.0222 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.614 | mm | 0.0305 | printed | lens table of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | 23.3 deg | 2.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
