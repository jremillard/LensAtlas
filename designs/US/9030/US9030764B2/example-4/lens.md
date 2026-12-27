# Camera lens, 6 elements, 1.57 mm

- lens: US9030764B2/example-4
- source: US9030764B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 1.57 mm.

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
| 1 | 16.4185 | 1.0001 | 1.7725 / 49.6 | element 1 |
| 2 | 3.5796 | 1.71564 | air |  |
| 3 | 12.9987 | 1.00002 | 1.5339 / 55.9 | element 2 |
| 4 | 1.7329 | 1.4693 | air |  |
| 5 | -19.3883 | 1.70001 | 1.614 / 25.5 | element 3 |
| 6 | -5.0143 | 1.47765 | air |  |
| 7 | infinity | 0.20001 | air | stop |
| 8 | 3.884 | 2.20737 | 1.755 / 52.3 | element 4 |
| 9 | -3.9858 | 0.40896 | air |  |
| 10 | -2.866 | 0.60213 | 1.9229 / 18.9 | element 5 |
| 11 | -50.9187 | 0.10004 | air |  |
| 12 | 4.599 | 1.51366 | 1.5339 / 55.9 | element 6 |
| 13 | -4.5989 | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.11226 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
