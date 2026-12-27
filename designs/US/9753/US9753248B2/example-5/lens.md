# Camera lens, 5 elements, 4.63 mm

- lens: US9753248B2/example-5
- source: US9753248B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 4.63 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.6304 | 1.15 | 1.755 / 52.3 | element 1 |
| 2 | 3.063 | 2.3097 | air |  |
| 3 | 7.471 | 3.7511 | 1.83481 / 42.7 | element 2 |
| 4 | -6.423 | -0.1 | air |  |
| 5 | infinity | 1.9999 | air | stop |
| 6 | -2.4341 | 0.74 | 1.6336 / 23.6 | element 3 |
| 7 | 6.2965 | 0.15 | air |  |
| 8 | 4.1942 | 1.756 | 1.53156 / 55.1 | element 4 |
| 9 | -6.3387 | 0.2285 | air |  |
| 10 | 3.5998 | 1.7801 | 1.53156 / 55.1 | element 5 |
| 11 | infinity | 3 | air |  |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.6116 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
