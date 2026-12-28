# Wide-angle lens, 6 elements, 3.36 mm, f/2

- lens: US8711492B2/embodiment-4
- source: US8711492B2
- example: Embodiment 4, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Monofocal photographing lens
assembly". It has 6 elements and 2 aspheric surfaces. The focal length is 3.36 mm at f/2, with a
half field of 80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.958 | 1.663 | 1.72 / 50.4 | element 1 |
| 2 | 2.5 | 1.33 | air |  |
| 3 | 11.151 | 3.6 | 1.805 / 25.4 | element 2 |
| 4 | 1200.48 | 0.054 | air |  |
| 5 | infinity | 0.327 | air | stop |
| 6 | -7.415 | 1.716 | 1.516 / 64.1 | element 3 |
| 7 | -3.514 | 0.1 | air |  |
| 8 | 24.809 | 3.458 | 1.729 / 54.7 | element 4, asphere |
| 9 | -7.01 | 0.07 | air | asphere |
| 10 | 13201.975 | 0.6 | 1.847 / 23.8 | element 5 |
| 11 | 5.5 | 0.01 | air |  |
| 12 | 5.5 | 2.871 | 1.729 / 54.7 | element 6 |
| 13 | -17.702 | 0.5 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.2 |  |
| 17 | infinity | 3.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 18.05 | -2.2784E-03 | -1.675E-04 | 1.6319E-05 | -3.4708E-06 |
| 9 | 1.6354 | -3.1197E-04 | -4.6504E-06 | -1.5713E-06 | -4.0133E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.96 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.25 | mm | 0.09 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.86 | mm | 0.0629 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.07 | mm | 0.0486 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
