# Zoom lens, 10 elements, 41.042 to 115.84 mm, f/11.4 to 32.18

- lens: US11229349B2/table-16
- source: US11229349B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.042 to 115.84
- f_number: 11.4 to 32.18
- half_field_deg: 15.16 to 5.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Variable-magnification optical system and imaging
apparatus". It has 10 elements with spherical surfaces only. The focal length is 41.042 to 115.84 mm
at f/11.4 to 32.18, with a half field of 15.16 to 5.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 41.042 | 11.401 | 15.164 | 1.96 | 32.024 | 33.39 |
| 2 | 65.022 | 18.062 | 9.434 | 16.551 | 27.029 | 23.795 |
| 3 | 115.84 | 32.178 | 5.274 | 27.994 | 37.155 | 2.226 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.852 | air | stop |
| 2 | -9.018 | 0.5 | 1.8503 / 32.27 | element 1 |
| 3 | -10.789 | 0.2 | air |  |
| 4 | 308.653 | 2.66 | 1.497 / 81.61 | element 2 |
| 5 | -14.998 | d5 | air |  |
| 6 | -14.091 | 0.7 | 1.8348 / 42.72 | element 3 |
| 7 | 44.283 | 1.24 | air |  |
| 8 | -19.461 | 1 | 1.8348 / 42.72 | element 4 |
| 9 | -42.747 | 0.2 | air |  |
| 10 | 120.455 | 4.022 | 1.6477 / 33.84 | element 5 |
| 11 | -15.011 | d11 | air |  |
| 12 | 164.593 | 6.656 | 1.6385 / 55.45 | element 6 |
| 13 | -43.55 | 0.2 | air |  |
| 14 | 47.16 | 9.112 | 1.497 / 81.61 | element 7 |
| 15 | -38.35 | 1.5 | 1.8467 / 23.78 | element 8 |
| 16 | -124.286 | d16 | air |  |
| 17 | -74.575 | 4.318 | 1.8467 / 23.78 | element 9 |
| 18 | -18.298 | 1.5 | 1.8503 / 32.27 | element 10 |
| 19 | 63.815 | 11.766 | air |  |
| 20 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.042 | mm | 0.164 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.531 | mm | 0.0621 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.164 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 65.022 | mm | 0.26 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.531 | mm | 0.0621 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.434 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 115.84 | mm | 0.463 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.531 | mm | 0.0621 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.274 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 15.4431): printed 15.531 is the fixed distance to the image
  plane; paraxial focus is 15.443.
- **Doubtful value** `bf_2` (calculated 15.4195): same, paraxial focus 15.420.
- **Doubtful value** `bf_3` (calculated 15.4535): same, paraxial focus 15.454.
