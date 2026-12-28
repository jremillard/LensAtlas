# Zoom lens, 9 elements, 41.197 to 77.501 mm, f/11.44 to 21.53

- lens: US11229349B2/table-11
- source: US11229349B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.197 to 77.501
- f_number: 11.44 to 21.53
- half_field_deg: 14.84 to 7.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Variable-magnification optical system and imaging
apparatus". It has 9 elements with spherical surfaces only. The focal length is 41.197 to 77.501 mm
at f/11.44 to 21.53, with a half field of 14.84 to 7.72 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 |
|---|---|---|---|---|---|---|
| 1 | 41.197 | 11.444 | 14.837 | 2.183 | 25.631 | 15.078 |
| 2 | 57.04 | 15.845 | 10.55 | 9.497 | 23.217 | 10.178 |
| 3 | 77.501 | 21.528 | 7.716 | 14.873 | 24.709 | 3.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.852 | air | stop |
| 2 | 21.319 | 0.5 | 1.8467 / 23.78 | element 1 |
| 3 | 16.922 | 2.047 | 1.497 / 81.61 | element 2 |
| 4 | -55.92 | d4 | air |  |
| 5 | -22.209 | 1 | 1.8348 / 42.72 | element 3 |
| 6 | 13.561 | 3.284 | 1.7618 / 26.61 | element 4 |
| 7 | 2008.731 | d7 | air |  |
| 8 | infinity | 5.203 | 1.623 / 58.12 | element 5 |
| 9 | -30.09 | 0.2 | air |  |
| 10 | 44.482 | 8.56 | 1.7433 / 49.22 | element 6 |
| 11 | -24.54 | 1.5 | 1.8467 / 23.78 | element 7 |
| 12 | -101.496 | d12 | air |  |
| 13 | -24.067 | 4.045 | 1.8467 / 23.78 | element 8 |
| 14 | -12.98 | 1.5 | 1.7205 / 34.71 | element 9 |
| 15 | 78.037 | 11.624 | air |  |
| 16 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.197 | mm | 0.165 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.389 | mm | 0.0616 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.837 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 57.04 | mm | 0.228 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.389 | mm | 0.0616 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.55 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 77.501 | mm | 0.31 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.389 | mm | 0.0616 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.716 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
