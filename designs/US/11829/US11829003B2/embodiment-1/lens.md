# Camera lens, 10 elements, 70 mm, f/1.86

- lens: US11829003B2/embodiment-1
- source: US11829003B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 70
- f_number: 1.86
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SAMYANG OPTICS CO., LTD from the patent "Telephoto lens optical system with large
aperture and inner-focus type". It has 10 elements with spherical surfaces only. The focal length is
70 mm at f/1.86, with a half field of 17.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.1102 | 6.949 | 1.92286 / 20.88 | element 1 |
| 2 | 158.4905 | 0.1 | air |  |
| 3 | 27.8257 | 6.849 | 1.497 / 81.61 | element 2 |
| 4 | 2251.825 | 1.3 | 1.92286 / 20.88 | element 3 |
| 5 | 21.2169 | 1.431 | air |  |
| 6 | 27.3929 | 4.185 | 1.7725 / 49.62 | element 4 |
| 7 | 185.9536 | 1.25809 | air |  |
| 8 | 458.1062 | 1.3 | 1.713 / 53.94 | element 5 |
| 9 | 24.8847 | 7.57448 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 63.7961 | 1.3 | 1.92286 / 20.88 | element 6 |
| 12 | 23.906 | 3.451 | 1.7725 / 49.62 | element 7 |
| 13 | 122.1607 | 11.703 | air |  |
| 14 | -49.2877 | 1.3 | 1.497 / 81.61 | element 8 |
| 15 | -139.694 | 0.1 | air |  |
| 16 | 100.9414 | 4.823 | 2.001 / 29.13 | element 9 |
| 17 | -40.1384 | 6.469 | air |  |
| 18 | -31.1879 | 1.3 | 1.54072 / 47.2 | element 10 |
| 19 | -267.223 | 18.419 | air |  |
| 20 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.5 | air | added in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.633 | mm | 0.0825 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus, number of
  surfaces.
- The last surface of Table 1 (21, flat, gap D3 = 0.5 to the image) follows the filter.
