# Camera lens, 10 elements, 9.686 mm, f/1.86

- lens: US12235518B2/embodiment-4
- source: US12235518B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.686
- f_number: 1.86
- half_field_deg: 27.43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 10
elements with spherical surfaces only. The focal length is 9.686 mm at f/1.86, with a half field of
27.43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.4285 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.72 | 2.17 | 1.8 / 46 | element 1 |
| 2 | 24.95 | 0.14 | air |  |
| 3 | 12.4 | 0.85 | 1.5 / 81 | element 2 |
| 4 | 5.01 | 3.21 | air |  |
| 5 | -10.48 | 0.63 | 1.64 / 60 | element 3 |
| 6 | 17.9 | 1.39 | air |  |
| 7 | 297.91 | 2.03 | 1.75 / 52 | element 4 |
| 8 | -10.42 | 0.13 | air |  |
| 9 | 14.48 | 1.77 | 1.88 / 41 | element 5 |
| 10 | 249.36 | 0.47 | air |  |
| 11 | infinity | 2.16 | air | stop |
| 12 | -16.51 | 0.75 | 1.92 / 20 | element 6 |
| 13 | 30 | 0.7 | air |  |
| 14 | -19.08 | 3.16 | 1.6 / 70 | element 7 |
| 15 | -8.35 | 0.15 | air |  |
| 16 | 12.77 | 3.39 | 1.6 / 72 | element 8 |
| 17 | -18.86 | 4.57 | air |  |
| 18 | -8.65 | 0.88 | 1.6 / 43 | element 9 |
| 19 | -31.74 | 0.32 | air |  |
| 20 | 19.44 | 1.58 | 1.9 / 41 | element 10 |
| 21 | 390.86 | 4.57 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.686 | mm | 0.0387 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 34.93 | mm | 0.279 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.44 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.21 | mm | 0.0817 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.42 | mm | 0.107 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.34 | mm | 0.139 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.38 | mm | 0.091 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 22.21 | mm | 0.178 | printed | TABLE-US-00007 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 13.19 | mm | 0.106 | printed | TABLE-US-00007 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -20 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 22.59 | mm | 0.181 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element6` (calculated -11.4866): index rounded (to 1.92 or 1.80), too coarse
  for the printed element focal length.
