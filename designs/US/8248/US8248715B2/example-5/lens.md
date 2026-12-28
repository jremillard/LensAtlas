# Camera lens, 6 elements, 2.13 mm

- lens: US8248715B2/example-5
- source: US8248715B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 2.13 mm.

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
| 1 | 15 | 1.91 | 1.8348 / 42.7 | element 1 |
| 2 | 4.69 | 2.51 | air |  |
| 3 | -67.69 | 0.88 | 1.755 / 52.3 | element 2 |
| 4 | 3.63 | 1.77 | air |  |
| 5 | 9.45 | 2.4 | 1.8467 / 23.8 | element 3 |
| 6 | -17.3 | 2.97 | air |  |
| 7 | infinity | 1.17 | air | stop |
| 8 | 13.16 | 2.8 | 1.755 / 52.3 | element 4 |
| 9 | -3.8 | 0.3 | air |  |
| 10 | -3.33 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | -8.33 | 0.1 | air |  |
| 12 | 6.78 | 2.2 | 1.6779 / 55.3 | element 6 |
| 13 | -23.5 | 3.34 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.00852 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.4 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
