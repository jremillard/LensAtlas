# Miniature camera lens, 6 elements, 9.41 mm, f/2.8

- lens: US9001434B2/embodiment-8
- source: US9001434B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.41
- f_number: 2.8
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system and image
capturing device". It has 6 elements and 11 aspheric surfaces. The focal length is 9.41 mm at f/2.8,
with a half field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.646 | 1.529 | 1.587 / 59.5 | element 1, asphere |
| 2 | 24.048 | 0.059 | air | asphere |
| 3 | infinity | 0.857 | air | stop, asphere |
| 4 | 10.778 | 0.4 | 1.64 / 23.3 | element 2, asphere |
| 5 | 6.006 | 0.343 | air | asphere |
| 6 | 18.735 | 1.866 | 1.535 / 55.7 | element 3, asphere |
| 7 | -5.903 | 0.656 | air | conic |
| 8 | -1.693 | 0.79 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.652 | 0.156 | air | conic |
| 10 | 4.603 | 1.578 | 1.535 / 55.7 | element 5, asphere |
| 11 | infinity | 0.892 | air | asphere |
| 12 | -13.87 | 2.374 | 1.544 / 55.9 | element 6, asphere |
| 13 | 8.12 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.32504 | 6.8875E-06 | 0 | 0 | 0 | 0 | 0 | -7.4977E-10 |
| 2 | -42.514 | -1.2393E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | -1.6378E-05 | -4.8234E-06 | 3.6809E-06 | -2.4174E-08 | -1.2473E-08 | 0 |
| 4 | -43.05 | -6.6525E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0.8936 | -1.1454E-02 | 0 | 0 | -1.4269E-06 | -1.1517E-05 | 0 | 0 |
| 6 | 3.9145 | -3.1021E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0.0595 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | -3.743 | -5.5142E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -4.244 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -11.568 | -3.2984E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1 | -3.4041E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 1.7389 | -1.9452E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -1.18093 | -3.3709E-03 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.41 | mm | 0.0376 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.19 | mm | 0.0975 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.92 | mm | 0.175 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.62 | mm | 0.069 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.79 | mm | 0.0863 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.6 | mm | 0.0688 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.07 | mm | 0.0726 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
