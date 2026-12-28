# Camera lens, 10 elements, 84 mm, f/1.45

- lens: US12326542B2/embodiment-2
- source: US12326542B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84
- f_number: 1.45
- half_field_deg: 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SAMYANG OPTICS CO., LTD from the patent "Lens optical system". It has 10 elements
with spherical surfaces only. The focal length is 84 mm at f/1.45, with a half field of 14.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.369 | 8.128 | 1.94595 / 17.98 | element 1 |
| 2 | 267.229 | 3.444 | air |  |
| 3 | 42.082 | 10.265 | 1.59282 / 68.62 | element 2 |
| 4 | -1009.05 | 1.9 | 1.94595 / 17.98 | element 3 |
| 5 | 31.157 | 2.949 | air |  |
| 6 | 35.525 | 7.158 | 1.83481 / 42.72 | element 4 |
| 7 | 202.347 | 2.22311 | air |  |
| 8 | 2411.287 | 1.9 | 1.70154 / 41.15 | element 5 |
| 9 | 30.502 | 10.27521 | air |  |
| 10 | infinity | 5 | air | stop |
| 11 | 113.666 | 3 | 1.62004 / 36.3 | element 6 |
| 12 | 16.741 | 12.404 | 1.60311 / 60.69 | element 7 |
| 13 | -48.669 | 3.012 | air |  |
| 14 | -32.362 | 3 | 1.70154 / 41.15 | element 8 |
| 15 | 44.585 | 7.319 | 2.00069 / 25.46 | element 9 |
| 16 | -43.277 | 13.664 | air |  |
| 17 | -34.024 | 3 | 1.94595 / 17.98 | element 10 |
| 18 | -61.45 | 13 | air |  |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84 | mm | 0.336 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
