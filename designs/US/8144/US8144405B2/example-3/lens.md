# Camera lens, 4 elements, 0.87 mm, f/17.18

- lens: US8144405B2/example-3
- source: US8144405B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.87
- f_number: 17.18
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements with spherical surfaces only. The focal length is 0.87 mm at f/17.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.49 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 3.9435 | 2.49 | air |  |
| 3 | -2.6335 | 1.1 | 1.53389 / 56 | element 2 |
| 4 | 2.6663 | 0.78 | air |  |
| 5 | 2.4573 | 2.15 | 1.61396 / 25.5 | element 3 |
| 6 | 65.5898 | 0.45 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | -3.7962 | 1.5 | 1.53389 / 56 | element 4 |
| 9 | -0.9741 | 1.164 | air |  |
| 10 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 11 | infinity | 1.18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.87 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.74 | mm | 0.011 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
