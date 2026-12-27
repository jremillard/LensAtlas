# Camera lens, 6 elements, 9.72 mm

- lens: US9753256B2/example-5
- source: US9753256B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.72
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 9.72 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6032 | 1.3 | 1.5891 / 61.1 | element 1 |
| 2 | 5.6032 | 1.71617 | air |  |
| 3 | 12.8058 | 2.5 | 1.5176 / 63.5 | element 2 |
| 4 | -15.0189 | 0.1 | air |  |
| 5 | 6.4326 | 2.65 | 1.883 / 40.8 | element 3 |
| 6 | 16.495 | 0.97343 | air |  |
| 7 | infinity | 0.30013 | air | stop |
| 8 | -60.3046 | 0.70002 | 1.9229 / 18.9 | element 4 |
| 9 | 5.3341 | 1.01135 | air |  |
| 10 | -13.5096 | 2.41838 | 1.883 / 40.8 | element 5 |
| 11 | -7.2075 | 0.10012 | air |  |
| 12 | 7.9925 | 2.30001 | 1.618 / 63.3 | element 6 |
| 13 | -100 | 4.7 | air |  |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.33203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.72 | mm | 0.0389 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
