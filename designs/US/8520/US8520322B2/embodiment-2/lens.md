# Camera lens, 5 elements, 17.15 mm, f/5

- lens: US8520322B2/embodiment-2
- source: US8520322B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.15
- f_number: 5
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co., Ltd. from the patent "Lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 17.15 mm at f/5, with a half field of 38.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1422 | 2.6 | 1.583 / 30.2 | element 1, asphere |
| 2 | 5.3471 | 1.073 | air | asphere |
| 3 | 39.4215 | 0.826 | 1.514 / 56.8 | element 2, asphere |
| 4 | -91.9776 | 0.397 | air | asphere |
| 5 | infinity | 0.17 | air | stop |
| 6 | 35.652 | 3.06 | 1.772 / 49.6 | element 3 |
| 7 | -4.507 | 0.01 | air |  |
| 8 | -4.506 | 2.29 | 1.847 / 23.8 | element 4 |
| 9 | -7.53 | 3.17 | air |  |
| 10 | -4.954 | 0.9 | 1.487 / 70.4 | element 5 |
| 11 | -37.909 | 5 | air |  |
| 12 | infinity | 0.7 | 1.516 / 64.1 |  |
| 13 | infinity | 2.608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.169735 | 1.25065E-04 | 6.57459E-06 | -6.10771E-08 | 0 |
| 2 | 1.7746 | 9.82257E-05 | 8.14013E-05 | -9.82062E-06 | 1.92912E-06 |
| 3 | 7.35998 | -2.57259E-03 | -1.36673E-04 | 5.21075E-06 | -3.09192E-06 |
| 4 | -90 | -3.7694E-03 | -1.69435E-04 | -1.41713E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.15 | mm | 0.0686 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -78.2 | mm | 0.626 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 53.85 | mm | 0.431 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.36 | mm | 0.0429 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.3 | mm | 0.162 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.79 | mm | 0.0943 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
