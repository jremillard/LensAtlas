# Zoom lens, 10 elements, 41.158 to 77.548 mm, f/13.72 to 25.85

- lens: US11229349B2/table-6
- source: US11229349B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.158 to 77.548
- f_number: 13.72 to 25.85
- half_field_deg: 15.01 to 7.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Variable-magnification optical system and imaging
apparatus". It has 10 elements with spherical surfaces only. The focal length is 41.158 to 77.548 mm
at f/13.72 to 25.85, with a half field of 15.01 to 7.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | 41.158 | 13.72 | 15.013 | 1.922 | 24.236 | 17.4 |
| 2 | 56.997 | 18.999 | 10.59 | 9.924 | 22.607 | 11.027 |
| 3 | 77.548 | 25.849 | 7.712 | 15.232 | 25.282 | 3.044 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.852 | air | stop |
| 2 | 23.278 | 0.8 | 1.8467 / 23.78 | element 1 |
| 3 | 19 | 1.949 | 1.497 / 81.61 | element 2 |
| 4 | -49.084 | d4 | air |  |
| 5 | -112.313 | 1 | 1.8348 / 42.72 | element 3 |
| 6 | 46.171 | 1.906 | air |  |
| 7 | -10.095 | 1.5 | 1.8061 / 33.27 | element 4 |
| 8 | 48.626 | 4.298 | 1.7408 / 27.76 | element 5 |
| 9 | -13.729 | d9 | air |  |
| 10 | 99.898 | 5.752 | 1.497 / 81.61 | element 6 |
| 11 | -32.513 | 0.2 | air |  |
| 12 | 34.34 | 7.321 | 1.497 / 81.61 | element 7 |
| 13 | -34.801 | 1.5 | 1.8467 / 23.78 | element 8 |
| 14 | -85.464 | d14 | air |  |
| 15 | -27.869 | 3.373 | 1.8467 / 23.78 | element 9 |
| 16 | -15.115 | 1.5 | 1.7234 / 37.99 | element 10 |
| 17 | 102.739 | 11.47 | air |  |
| 18 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.158 | mm | 0.165 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.236 | mm | 0.0609 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.013 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 56.997 | mm | 0.228 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.236 | mm | 0.0609 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.59 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 77.548 | mm | 0.31 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.236 | mm | 0.0609 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.712 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 15.1609): printed back focus 15.236 is the fixed distance to
  the image plane (11.47 + 4.2/1.5168 + 1); paraxial focus at this position is 15.161.
- **Doubtful value** `bf_2` (calculated 15.1636): same, paraxial focus 15.164.
