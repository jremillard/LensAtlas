# Wide-angle lens, 7 elements, 4.76 mm, f/2.2

- lens: US10642003B2/table-4
- source: US10642003B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 2.2
- half_field_deg: 95.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing module". It has 7 elements with spherical surfaces only. The focal length is 4.76 mm at
f/2.2, with a half field of 95.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.71478323 | 4.977 | 2.001 / 29.13 | element 1 |
| 2 | 9.527614761 | 13.737 | air |  |
| 3 | -14.88061107 | 5 | 2.001 / 29.13 | element 2 |
| 4 | -20.42046946 | 10.837 | air |  |
| 5 | 182.4762997 | 5 | 1.847 / 23.78 | element 3 |
| 6 | -46.71963608 | 13.902 | air |  |
| 7 | infinity | 0.85 | air | stop |
| 8 | 28.60018103 | 4.095 | 1.834 / 37.35 | element 4 |
| 9 | -35.08507586 | 0.323 | air |  |
| 10 | 18.25991342 | 1.539 | 1.609 / 46.44 | element 5 |
| 11 | -36.99028878 | 0.546 | air |  |
| 12 | -18.24574524 | 5 | 2.002 / 19.32 | element 6 |
| 13 | 15.33897192 | 0.215 | air |  |
| 14 | 16.13218937 | 4.933 | 1.517 / 64.2 | element 7 |
| 15 | -11.24007 | 8.664 | air |  |
| 16 | infinity | 1 | 1.517 / 64.2 |  |
| 17 | infinity | 1.007 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7601 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.647 | mm | 0.101 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -99.541 | mm | 0.796 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.046 | mm | 0.352 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.369 | mm | 0.155 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.223 | mm | 0.162 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.668 | mm | 0.0613 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 13.62 | mm | 0.109 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element6` (calculated -7.73993): printed f6 is 1% off the listed index
  (n=2.002, high dispersion), apparently another wavelength.
