# Camera lens, 10 elements, 9.684 mm, f/1.86

- lens: US12235518B2/embodiment-5
- source: US12235518B2
- example: Embodiment 5, TABLE-US-00011 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.684
- f_number: 1.86
- half_field_deg: 27.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 10
elements with spherical surfaces only. The focal length is 9.684 mm at f/1.86, with a half field of
27.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.342 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.36 | 1.64 | 1.75 / 52 | element 1 |
| 2 | 48.08 | 0.2 | air |  |
| 3 | 9.05 | 0.76 | 1.5 / 80 | element 2 |
| 4 | 4.84 | 2.85 | air |  |
| 5 | -10.2 | 0.6 | 1.64 / 60 | element 3 |
| 6 | 24.61 | 0.82 | air |  |
| 7 | -18.97 | 2 | 1.8 / 46 | element 4 |
| 8 | -10.13 | 0.2 | air |  |
| 9 | 13.86 | 2.02 | 1.88 / 40 | element 5 |
| 10 | -49.19 | 0.5 | air |  |
| 11 | infinity | 2.37 | air | stop |
| 12 | -13.63 | 0.84 | 1.8 / 22 | element 6 |
| 13 | 20.97 | 0.74 | air |  |
| 14 | -33.69 | 2.62 | 1.56 / 70 | element 7 |
| 15 | -8.54 | 0.2 | air |  |
| 16 | 14.75 | 3.5 | 1.6 / 70 | element 8 |
| 17 | -13.73 | 3.59 | air |  |
| 18 | -9.03 | 0.96 | 1.64 / 33 | element 9 |
| 19 | -31.52 | 0.4 | air |  |
| 20 | 45.61 | 1.71 | 1.88 / 40 | element 10 |
| 21 | -32.93 | 6.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.684 | mm | 0.0387 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 54.07 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.08 | mm | 0.177 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.15 | mm | 0.0892 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.56 | mm | 0.196 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.42 | mm | 0.0994 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.13 | mm | 0.081 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 19.64 | mm | 0.157 | printed | TABLE-US-00011 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 12.4 | mm | 0.0992 | printed | TABLE-US-00011 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -20 | mm | 0.16 | printed | TABLE-US-00011 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 21.86 | mm | 0.175 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element6` (calculated -10.2157): index rounded (to 1.92 or 1.80), too coarse
  for the printed element focal length.
