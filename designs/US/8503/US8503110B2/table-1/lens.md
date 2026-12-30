# Camera lens, 6 elements, 24.6 mm, f/2.89

- lens: US8503110B2/table-1
- source: US8503110B2
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.6
- f_number: 2.89
- half_field_deg: 30.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system, wide-angle lens, optical apparatus
equipped with lens system, and method for manufacturing lens system". It has 6 elements with
spherical surfaces only. The focal length is 24.6 mm at f/2.89, with a half field of 30.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.54 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.236 | 1.4 | 1.618 / 63.38 | element 1 |
| 2 | 8.9976 | 3 | air |  |
| 3 | 16.9627 | 4 | 1.8061 / 40.94 | element 2 |
| 4 | -15.017 | 1.2 | 1.60342 / 38.02 | element 3 |
| 5 | 44.6376 | 1.4 | air |  |
| 6 | infinity | 3.6 | air | stop |
| 7 | -14.2114 | 1.2 | 1.80518 / 25.43 | element 4 |
| 8 | 94.384 | 0.6 | air |  |
| 9 | -54.4047 | 3.5 | 1.713 / 53.85 | element 5 |
| 10 | -10.6526 | 0.1 | air |  |
| 11 | 54.8584 | 2.5 | 1.72 / 50.24 | element 6 |
| 12 | -77.9901 | 25.916965 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.6 | mm | 0.0984 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 25.917 | mm | 0.104 | printed | lens table of Table 1 in text.md |
| ih | image height of the chief ray, magnitude | 30.54 deg | 14.2 | mm | 0.284 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
