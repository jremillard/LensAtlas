# Camera lens, 6 elements, 4.72 mm

- lens: US9453988B2/example-10
- source: US9453988B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.72
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.72 mm.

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
| 1 | 18.7618 | 0.80027 | 1.58913 / 61.1 | element 1 |
| 2 | 2.7409 | 2.54268 | air |  |
| 3 | 8.5466 | 3.0002 | 1.83481 / 42.7 | element 2 |
| 4 | -5.7946 | -0.1 | air |  |
| 5 | infinity | 1.19089 | air | stop |
| 6 | -4.3427 | 0.7 | 1.6336 / 23.6 | element 3 |
| 7 | 6.2952 | 0.40004 | air |  |
| 8 | 5.8772 | 1.72103 | 1.491 / 57.6 | element 4 |
| 9 | -13.2944 | 0.22 | air |  |
| 10 | 3.7588 | 2.4 | 1.491 / 57.6 | element 5 |
| 11 | -10.1934 | 0.7 | air |  |
| 12 | -14.7046 | 0.7 | 1.84666 / 23.8 | element 6 |
| 13 | -98.6031 | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 3.165 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.72 | mm | 0.0189 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
