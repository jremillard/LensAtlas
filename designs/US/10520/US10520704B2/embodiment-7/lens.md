# Camera lens, 6 elements, 6.08 mm, f/1.65

- lens: US10520704B2/embodiment-7
- source: US10520704B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: 1.65
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image capturing
apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length is
6.08 mm at f/1.65, with a half field of 29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.397 | 2.89 | 1.804 / 46.5 | element 1 |
| 2 | -15.455 | 1.056 | air |  |
| 3 | -2.41 | 1 | 1.639 / 23.5 | element 2, asphere |
| 4 | -3.784 | 0.08 | air | asphere |
| 5 | 22.843 | 2.42 | 1.804 / 46.5 | element 3 |
| 6 | -10.899 | -0.258 | air |  |
| 7 | infinity | 0.358 | air | stop |
| 8 | 3.522 | 1.008 | 1.534 / 55.9 | element 4, asphere |
| 9 | 3.973 | 2.29 | air | asphere |
| 10 | infinity | 0.231 | air |  |
| 11 | 8.798 | 3.114 | 1.534 / 55.9 | element 5, asphere |
| 12 | -2.564 | 0.182 | air | asphere |
| 13 | -1.778 | 1.03 | 1.639 / 23.5 | element 6, asphere |
| 14 | -4.34 | 2 | air | asphere |
| 15 | infinity | 0.55 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.0043 | 2.915E-03 | -6.1768E-05 | 0 | 0 |
| 4 | -1.9369 | 3.9879E-03 | -5.8884E-05 | 0 | 0 |
| 8 | -0.88468 | -2.4779E-03 | -2.7146E-06 | 0 | 0 |
| 9 | 0.23993 | -5.069E-03 | -1.4755E-04 | 0 | 0 |
| 11 | 4.8852 | -6.4658E-04 | -1.0989E-04 | -2.5722E-05 | 1.7073E-06 |
| 12 | -4.0436 | -9.0838E-03 | 1.3464E-03 | -1.1002E-04 | 3.8049E-06 |
| 13 | -2.6916 | 2.7511E-03 | -7.5227E-05 | 7.1937E-06 | -4.7363E-07 |
| 14 | -8.5769 | 9.3168E-03 | -5.1578E-04 | 1.4179E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.0243 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.97 | mm | 0.224 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.51 | mm | 0.116 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.48 | mm | 0.0758 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.7 | mm | 0.262 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
