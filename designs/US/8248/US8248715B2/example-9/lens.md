# Camera lens, 6 elements, 1.45 mm

- lens: US8248715B2/example-9
- source: US8248715B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.45
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 1.45 mm.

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
| 1 | 20.1926 | 1.0938 | 1.755 / 52.3 | element 1 |
| 2 | 4.3916 | 2.475 | air |  |
| 3 | infinity | 0.8 | 1.755 / 52.3 | element 2 |
| 4 | 3.4899 | 1.6635 | air |  |
| 5 | -28.5642 | 2.4 | 1.9229 / 20.9 | element 3 |
| 6 | -7.0607 | 2.9498 | air |  |
| 7 | infinity | 1.9004 | air | stop |
| 8 | 11.7305 | 2.8 | 1.755 / 52.3 | element 4 |
| 9 | -3.4584 | 0.3502 | air |  |
| 10 | -2.9601 | 1.0003 | 1.9229 / 18.9 | element 5 |
| 11 | -6.4556 | 0.1 | air |  |
| 12 | 5.5165 | 2.2004 | 1.713 / 53.9 | element 6 |
| 13 | -177.1909 | 2.3303 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.45 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 1.95 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
