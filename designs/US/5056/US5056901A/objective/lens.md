# Mapping camera lens, 11 elements, 1 mm, f/4

- lens: US5056901A/objective
- source: US5056901A
- example: Table of the embodiment in text.md
- type: mapping camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A mapping camera lens by Jenoptik Jena G.m.b.H. from the patent "Wide-angle objective". It has 11
elements with spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 45
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.2149 | 0.0722 | 1.51985 / 60.8 | element 1 |
| 2 | 0.477 | 0.2196 | air |  |
| 3 | 0.642 | 0.2297 | 1.70065 / 46.67 | element 2 |
| 4 | 1.9039 | 0.0984 | 1.52294 / 59.9 | element 3 |
| 5 | 0.7094 | 0.0345 | air |  |
| 6 | 0.6349 | 0.1967 | 1.69649 / 53.29 | element 4 |
| 7 | -0.6241 | 0.0394 | 1.55156 / 45.13 | element 5 |
| 8 | 0.7164 | 0.0623 | 1.69649 / 53.29 | element 6 |
| 9 | 1.6418 | 0.0842 | air |  |
| 10 | -6.4468 | 0.128 | 1.43495 / 94.74 | element 7 |
| 11 | -0.2319 | 0.0017 | air |  |
| 12 | -0.2333 | 0.1588 | 1.7343 / 28.12 | element 8 |
| 13 | -0.4537 | 0.0013 | air |  |
| 14 | 1.4434 | 0.1645 | 1.72794 / 37.73 | element 9 |
| 15 | -3.0995 | 0.0722 | 1.57126 / 55.73 | element 10 |
| 16 | 1.3011 | 0.333 | air |  |
| 17 | -0.4671 | 0.0722 | 1.51859 / 63.86 | element 11 |
| 18 | -1.2586 | 0.269164 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table of the embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a focal length of 1. The text names a focal length of 150 mm, f/4 and a full
  angle of 90 degrees.
- The stop lies in the space between surfaces 9 and 10; its place there is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
