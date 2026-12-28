# Camera lens, 8 elements, 49 mm, f/1.84

- lens: US8482867B2/example-5
- source: US8482867B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49
- f_number: 1.84
- half_field_deg: 12.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporting the same". It has 8 elements with spherical surfaces only. The focal length
is 49 mm at f/1.84, with a half field of 12.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.881 | 4.04 | 1.816 / 46.62 | element 1 |
| 2 | -585.377 | 0.1 | air |  |
| 3 | 30.078 | 4.81 | 1.59282 / 68.63 | element 2 |
| 4 | -105.483 | 1 | 2.00069 / 25.46 | element 3 |
| 5 | 124.383 | 1.76 | air |  |
| 6 | infinity | 1.38 | air | stop |
| 7 | 49.317 | 1 | 1.5927 / 35.31 | element 4 |
| 8 | 28.403 | 2.24 | air |  |
| 9 | -65.163 | 0.99 | 1.51742 / 52.43 | element 5 |
| 10 | 21.202 | 16.58 | air |  |
| 11 | 61.511 | 3.13 | 1.7725 / 49.6 | element 6 |
| 12 | -58.914 | 0.1 | air |  |
| 13 | 50.956 | 3.37 | 1.59282 / 68.63 | element 7 |
| 14 | -57.226 | 7.18 | air |  |
| 15 | -34.734 | 1 | 1.85026 / 32.27 | element 8 |
| 16 | 114.221 | 8.98 | air |  |
| 17 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.85 | air |  |
| 19 | infinity | 0.82 | 1.54424 / 70.86 |  |
| 20 | infinity | 0.76 | 1.513 / 61.08 |  |
| 21 | infinity | 1.08 | 1.54424 / 70.86 |  |
| 22 | infinity | 0.45 | air |  |
| 23 | infinity | 0.8 | 1.507 / 63.38 |  |
| 24 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49 | mm | 0.196 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.765 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
