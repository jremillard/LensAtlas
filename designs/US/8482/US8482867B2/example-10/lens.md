# Camera lens, 7 elements, 47.46 mm, f/1.84

- lens: US8482867B2/example-10
- source: US8482867B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 47.46
- f_number: 1.84
- half_field_deg: 13.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporting the same". It has 7 elements with spherical surfaces only. The focal length
is 47.46 mm at f/1.84, with a half field of 13.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.21 | 4.85 | 1.816 / 46.62 | element 1 |
| 2 | -696.429 | 0.1 | air |  |
| 3 | 38.546 | 6.04 | 1.59282 / 68.62 | element 2 |
| 4 | -69.68 | 1 | 2.00069 / 25.46 | element 3 |
| 5 | 79.121 | 2.2 | air |  |
| 6 | infinity | 1.89 | air | stop |
| 7 | -84.999 | 0.79 | 1.497 / 81.54 | element 4 |
| 8 | 22.376 | 19.64 | air |  |
| 9 | 183.082 | 2.05 | 1.816 / 46.62 | element 5 |
| 10 | -53.617 | 0.1 | air |  |
| 11 | 30.944 | 4.65 | 1.59282 / 68.62 | element 6 |
| 12 | -71.308 | 7.41 | air |  |
| 13 | -41.882 | 1 | 1.72151 / 29.23 | element 7 |
| 14 | 40.015 | 8.94 | air |  |
| 15 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.85 | air |  |
| 17 | infinity | 0.82 | 1.54424 / 70.86 |  |
| 18 | infinity | 0.76 | 1.513 / 61.08 |  |
| 19 | infinity | 1.08 | 1.54424 / 70.86 |  |
| 20 | infinity | 0.45 | air |  |
| 21 | infinity | 0.8 | 1.507 / 63.38 |  |
| 22 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 47.46 | mm | 0.19 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.32 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
