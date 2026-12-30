# Camera lens, 4 elements, 5.24 mm, f/2.8

- lens: US7230775B2/example-2
- source: US7230775B2
- example: Example 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: 2.8
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Electronic imaging system". It has 4 elements
with spherical surfaces only. The focal length is 5.24 mm at f/2.8, with a half field of 24.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.636 | 0.713 | 1.7725 / 49.6 | element 1 |
| 2 | 2.237 | 3.173 | air |  |
| 3 | -101.818 | 1.729 | 1.62004 / 36.26 | element 2 |
| 4 | -4.003 | 1.332 | air |  |
| 5 | infinity | 1 | 1.49782 / 66.83 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 13.366 | 0.6 | 1.84666 / 23.78 | element 3 |
| 9 | 2.78 | 2.069 | 1.67003 / 47.23 | element 4 |
| 10 | -8.307 | 7.409633 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.021 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.41 | mm | 0.0296 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 24.5 deg | 2.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
