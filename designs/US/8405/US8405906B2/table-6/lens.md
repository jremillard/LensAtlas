# Camera lens, 19 elements, 71.4 mm, f/2.91

- lens: US8405906B2/table-6
- source: US8405906B2
- example: Table 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 2.91
- half_field_deg: 17.07
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for manufacturing zoom lens system". It has 19 elements with spherical surfaces only. The focal
length is 71.4 mm at f/2.91, with a half field of 17.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.065 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.5832 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 84.5495 | 10 | 1.49782 / 82.52 | element 2 |
| 3 | 3639.4392 | 0.1 | air |  |
| 4 | 103.9494 | 8 | 1.49782 / 82.52 | element 3 |
| 5 | -7215.7012 | 0.1 | air |  |
| 6 | 81.2067 | 8 | 1.603001 / 65.46 | element 4 |
| 7 | 754.5704 | 2 | air |  |
| 8 | 263.9907 | 2.2 | 1.834807 / 42.72 | element 5 |
| 9 | 33.5991 | 7.937 | air |  |
| 10 | -75.6559 | 2 | 1.48749 / 70.41 | element 6 |
| 11 | 40.2193 | 6 | 1.84666 / 23.78 | element 7 |
| 12 | 441.9323 | 4.468 | air |  |
| 13 | -46.1911 | 2.2 | 1.618 / 63.37 | element 8 |
| 14 | -442.6275 | 27.831 | air |  |
| 15 | -1661.3596 | 4.5 | 1.834807 / 42.72 | element 9 |
| 16 | -91.5486 | 0.1 | air |  |
| 17 | 128.628 | 7.5 | 1.49782 / 82.52 | element 10 |
| 18 | -60.0631 | 2 | 1.85026 / 32.35 | element 11 |
| 19 | -163.2706 | 21.949 | air |  |
| 20 | infinity | 1 | air | stop |
| 21 | 45.0978 | 2 | 1.84666 / 23.78 | element 12 |
| 22 | 29.5011 | 10 | 1.61772 / 49.78 | element 13 |
| 23 | 1494.5462 | 25 | air |  |
| 24 | -174.6589 | 5 | 1.84666 / 23.78 | element 14 |
| 25 | -29.3273 | 2 | 1.7495 / 35.04 | element 15 |
| 26 | 50.5294 | 5 | air |  |
| 27 | 104.6269 | 2 | 1.816 / 46.62 | element 16 |
| 28 | 37.1401 | 8 | 1.49782 / 82.52 | element 17 |
| 29 | -84.556 | 3.777 | air |  |
| 30 | 40.8781 | 8 | 1.48749 / 70.41 | element 18 |
| 31 | -282.5154 | 10 | air |  |
| 32 | -55.4388 | 2 | 1.816 / 46.62 | element 19 |
| 33 | -112.8659 | 48.51741 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 48.517 | mm | 0.194 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.065 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
