# Camera lens, 5 elements, 4.64 mm

- lens: US9753248B2/example-8
- source: US9753248B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.64
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 4.64 mm.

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
| 1 | 16.8419 | 1.15 | 1.755 / 52.3 | element 1 |
| 2 | 3.0503 | 2.1898 | air |  |
| 3 | 7.0361 | 3.7 | 1.83481 / 42.7 | element 2 |
| 4 | -6.6675 | -0.1 | air |  |
| 5 | infinity | 1.9999 | air | stop |
| 6 | -2.7185 | 0.9101 | 1.63355 / 23.6 | element 3 |
| 7 | 4.6307 | 0 | air |  |
| 8 | 4.6307 | 1.77 | 1.53159 / 55.4 | element 4 |
| 9 | -5.3753 | 0.27 | air |  |
| 10 | 3.3486 | 1.83 | 1.53159 / 55.4 | element 5 |
| 11 | infinity | 4 | air |  |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5962 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.64 | mm | 0.0186 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
