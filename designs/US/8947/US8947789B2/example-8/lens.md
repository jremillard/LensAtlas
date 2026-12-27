# Camera lens, 6 elements, 1.219 mm

- lens: US8947789B2/example-8
- source: US8947789B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.219
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 1.219 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.882998 / 40.8 | element 1 |
| 2 | 0.875 | 0.288 | air |  |
| 3 | 2.163 | 0.35 | 1.806098 / 40.92 | element 2 |
| 4 | 1 | 1.1 | 1.647689 / 33.79 | element 3 |
| 5 | infinity | 0 | air |  |
| 6 | 0.37 | 0.035 | air | stop |
| 7 | infinity | 1.006 | 1.696803 / 55.6 | element 4 |
| 8 | -1.938 | 0.2 | air |  |
| 9 | 3.484 | 1.15 | 1.620408 / 60.3 | element 5 |
| 10 | -1.12 | 0.4 | 1.92286 / 18.9 | element 6 |
| 11 | -2.184 | 0.429 | air |  |
| 12 | infinity | 3 | 1.559196 / 53.9 |  |
| 13 | infinity | 0.3 | 1.516329 / 64.1 |  |
| 14 | infinity | -0.139989 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.219 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.411 | mm | 0.00964 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
