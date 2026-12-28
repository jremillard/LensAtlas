# Camera lens, 6 elements, 1.3 mm

- lens: US8248715B2/example-10
- source: US8248715B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 1.3 mm.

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
| 1 | 12.1321 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 4.5922 | 2.483 | air |  |
| 3 | 11.6323 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 2.3456 | 2.214 | air |  |
| 5 | -9.3919 | 2.955 | 1.9229 / 18.9 | element 3 |
| 6 | -5.9213 | 3.329 | air |  |
| 7 | infinity | 0.88 | air | stop |
| 8 | 7.4504 | 2.9 | 1.618 / 63.3 | element 4 |
| 9 | -2.9363 | 0.261 | air |  |
| 10 | -2.6236 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | -5.4232 | 0.2 | air |  |
| 12 | 5.4416 | 2.418 | 1.618 / 63.3 | element 6 |
| 13 | -18.5211 | 2.0766 | air |  |
| 14 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 1.97 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
