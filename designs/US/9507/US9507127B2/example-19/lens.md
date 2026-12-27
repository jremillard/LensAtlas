# Camera lens, 7 elements, 4.85 mm

- lens: US9507127B2/example-19
- source: US9507127B2
- example: Example 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.85 mm.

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
| 1 | 23.0106 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.8293 | 2.8 | air |  |
| 3 | -31.0317 | 3.5 | 1.9037 / 31.3 | element 2 |
| 4 | -12.1936 | 0.3 | air |  |
| 5 | 14.4831 | 2.104 | 1.5316 / 55.5 | element 3 |
| 6 | -26.9416 | 0.2 | air |  |
| 7 | infinity | 0.7482 | air | stop |
| 8 | -7.9475 | 0.8 | 1.6335 / 23.6 | element 4 |
| 9 | -220.9192 | 0.7558 | air |  |
| 10 | -83.0874 | 2.8242 | 1.5316 / 55.5 | element 5 |
| 11 | -7.8131 | 0.2 | air |  |
| 12 | 5.8685 | 4.2097 | 1.618 / 63.3 | element 6 |
| 13 | -9.0197 | 0.88 | air |  |
| 14 | -5.3751 | 0.8502 | 1.6335 / 23.6 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.97983 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
