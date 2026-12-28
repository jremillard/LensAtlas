# Miniature camera lens, 4 elements, 3.888 mm, f/1

- lens: US9958641B2/embodiment-4
- source: US9958641B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.888
- f_number: 1
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.888 mm at
f/1, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.670019454 | 7.998 | 1.565 / 54.5 | element 1, asphere |
| 2 | 1.746917987 | 12.581 | air | asphere |
| 3 | infinity | -0.616 | air | stop |
| 4 | 3.930042884 | 2.074 | 1.565 / 58 | element 2, asphere |
| 5 | -11.69551685 | 0.989 | air | asphere |
| 6 | -16.52238717 | 0.801 | 1.661 / 20.4 | element 3, asphere |
| 7 | 7.245785897 | 0.05 | air | asphere |
| 8 | 4.334011471 | 3.965 | 1.565 / 58 | element 4, asphere |
| 9 | -2.405817816 | 0.45 | air | asphere |
| 10 | infinity | 0.85 | 1.517 / 64.13 |  |
| 11 | infinity | 0.598 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.644918 | 1.500548E-04 | -4.596455E-07 | 1.051643E-07 | -8.993803E-10 |
| 2 | -0.7705157 | 2.513122E-04 | 6.215427E-04 | -4.37229E-05 | 1.116177E-06 |
| 4 | -0.6016311 | 8.955844E-04 | 6.654743E-05 | 1.092904E-05 | -1.527249E-06 |
| 5 | -24.88488 | -1.438135E-03 | 4.294092E-05 | 2.916946E-06 | -1.310421E-06 |
| 6 | -35.86288 | 2.660797E-03 | -2.258218E-03 | 2.101585E-05 | 1.68281E-05 |
| 7 | 4.53635 | 9.585163E-03 | -1.647093E-03 | -2.627373E-05 | 1.541524E-05 |
| 8 | -2.353731 | 1.826377E-04 | 2.387347E-04 | -7.886019E-05 | 4.097602E-06 |
| 9 | -3.782837 | -5.825593E-03 | 2.516191E-04 | 2.542939E-05 | -3.477041E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88783 | mm | 0.0156 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.974434 | mm | 0.136 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.45 | mm | 0.0596 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -7.51926): patent's element focal length is at the 555
  nm reference; the printed index 1.661 is the d-line value.
