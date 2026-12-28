# Camera lens, 7 elements, 43.8 mm, f/2

- lens: US8953260B2/embodiment-4
- source: US8953260B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 43.8
- f_number: 2
- half_field_deg: 18.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 43.8 mm at f/2, with a half field of 18.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.929 | 1 | 1.806099 / 33.3 | element 1 |
| 2 | 21.582 | 5.78 | 1.72916 / 54.7 | element 2 |
| 3 | -104.298 | 0.1 | air |  |
| 4 | 22.213 | 3.03 | 1.8042 / 46.5 | element 3 |
| 5 | 36.887 | 3.86 | air |  |
| 6 | -81.867 | 1 | 1.534463 / 65.2 | element 4 |
| 7 | 19.742 | 7.03 | air |  |
| 8 | infinity | 9.49 | air | stop in the patent, stop |
| 9 | 350 | 3.13 | 1.7725 / 49.6 | element 5 |
| 10 | -36.069 | 4.45 | air |  |
| 11 | 28.13 | 4.47 | 1.83481 / 42.7 | element 6 |
| 12 | -52.565 | 1.22 | air |  |
| 13 | -42.536 | 1 | 1.784719 / 25.7 | element 7 |
| 14 | 25.5 | 21.34 | air |  |
| 15 | infinity | 2 | 1.516798 / 64.2 |  |
| 16 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43.8 | mm | 0.175 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
