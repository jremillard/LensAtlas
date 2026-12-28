# Camera lens, 9 elements, 32 mm, f/1.24

- lens: US8427763B2/table-13
- source: US8427763B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32
- f_number: 1.24
- half_field_deg: 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system, optical device with lens system,
and method of manufacturing lens system". It has 9 elements with spherical surfaces only. The focal
length is 32 mm at f/1.24, with a half field of 14.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.93 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.657 | 5.5 | 1.59319 / 67.87 | element 1 |
| 2 | 329.892 | 0.3 | air |  |
| 3 | 22.5026 | 4.3 | 1.59319 / 67.87 | element 2 |
| 4 | 63.9805 | 0.2 | air |  |
| 5 | 21.4046 | 5.1 | 1.816 / 46.63 | element 3 |
| 6 | 21.5939 | 1.3 | air |  |
| 7 | 57.8235 | 1.3 | 1.6727 / 32.11 | element 4 |
| 8 | 10.5445 | 4.9 | air |  |
| 9 | infinity | 4 | air | stop |
| 10 | -11.274 | 1.3 | 1.69895 / 30.13 | element 5 |
| 11 | 56.3778 | 4.35 | 1.883 / 40.77 | element 6 |
| 12 | -19.0149 | 0.15 | air |  |
| 13 | 585.3078 | 2.85 | 1.755 / 52.29 | element 7 |
| 14 | -33.361 | 1.2 | air |  |
| 15 | 40.4389 | 4.3 | 1.883 / 40.77 | element 8 |
| 16 | -29.4995 | 1.4 | 1.76182 / 26.56 | element 9 |
| 17 | 880.5274 | 5.1894 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 19 | infinity | 4.6 | air |  |
| 20 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 23 | infinity | 0.515986 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.516 | mm | 0.016 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.93 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
