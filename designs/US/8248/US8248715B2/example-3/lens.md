# Camera lens, 6 elements, 2.14 mm

- lens: US8248715B2/example-3
- source: US8248715B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 2.14 mm.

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
| 1 | 16.57 | 1 | 1.755 / 52.3 | element 1 |
| 2 | 3.22 | 1.38 | air |  |
| 3 | 9.38 | 0.8 | 1.755 / 52.3 | element 2 |
| 4 | 2.85 | 0.81 | air |  |
| 5 | 7.17 | 2.12 | 1.9229 / 20.9 | element 3 |
| 6 | -20.98 | 1.66 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 11.14 | 2.5 | 1.755 / 52.3 | element 4 |
| 9 | -2.96 | 0.4 | air |  |
| 10 | -2.4 | 1 | 1.9229 / 18.9 | element 5 |
| 11 | -4.81 | 0.1 | air |  |
| 12 | 5.77 | 2.2 | 1.713 / 53.9 | element 6 |
| 13 | -29.8 | 2.09 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 2.4 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
