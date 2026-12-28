# Wide-angle lens, 10 elements, 6.25 mm, f/1.64

- lens: US12782688B2/embodiment-6
- source: US12782688B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.25
- f_number: 1.64
- half_field_deg: 50.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 10 elements and 8 aspheric surfaces.
The focal length is 6.25 mm at f/1.64, with a half field of 50.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.19 | 1.517 / 64.2 | element 1 |
| 2 | 4.343 | 2.017 | air |  |
| 3 | infinity | 0.138 | air |  |
| 4 | 3182.6857 | 3.3 | 1.656 / 21.3 | element 2, asphere |
| 5 | -14.3152 | 0.384 | air | asphere |
| 6 | infinity | 0.773 | air | stop |
| 7 | -9.8163 | 1.628 | 1.805 / 25.5 | element 3 |
| 8 | 179.7489 | 0.005 | 1.55 / 43.9 | element 4 |
| 9 | 179.7489 | 2.164 | 1.772 / 49.6 | element 5 |
| 10 | -9.8497 | -1.027 | air |  |
| 11 | infinity | 1.077 | air |  |
| 12 | 20.888 | 2.926 | 1.697 / 55.5 | element 6 |
| 13 | -15.8651 | 0.937 | air |  |
| 14 | 39.544 | 4.8 | 1.544 / 55.9 | element 7, asphere |
| 15 | -5.5645 | 0.03 | 1.485 / 53.2 | element 8, asphere |
| 16 | -5.5645 | 0.94 | 1.656 / 21.3 | element 9, asphere |
| 17 | -57.8092 | 2.068 | air | asphere |
| 18 | 9.18 | 1.8 | 1.656 / 21.3 | element 10, asphere |
| 19 | 12.0974 | 1 | air | asphere |
| 20 | infinity | 0.9 | 1.517 / 64.2 |  |
| 21 | infinity | 3.053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -95 | -1.074E-03 | 2.328E-04 | -8.653E-05 | 1.599E-05 | -1.612E-06 | 8.008E-08 | -1.462E-09 |
| 5 | 0.391552 | -1.07E-03 | 3.485E-04 | -1.117E-04 | 1.824E-05 | -1.58E-06 | 6.485E-08 | -8.511E-10 |
| 14 | 46.3302 | -4.089E-04 | 5.087E-06 | -7.997E-07 | 2.843E-08 | -5.217E-10 | 0 | 0 |
| 15 | -0.590496 | 2.664E-03 | -3.393E-04 | 2.137E-05 | -7.212E-07 | 1.211E-08 | -8.299E-11 | 0 |
| 16 | -0.590496 | 2.664E-03 | -3.393E-04 | 2.137E-05 | -7.212E-07 | 1.211E-08 | -8.299E-11 | 0 |
| 17 | 86.7436 | -1.09E-03 | 9.176E-06 | -2.347E-07 | 3.962E-08 | -1.63E-09 | 2.07E-11 | 0 |
| 18 | -15.8591 | -7.932E-04 | -1.028E-04 | 2.065E-06 | 6.343E-08 | -1.065E-09 | -3.222E-11 | 2.317E-13 |
| 19 | -25.3838 | -3.769E-04 | -9.514E-05 | 4.261E-06 | -4.613E-08 | -1.624E-09 | 7.472E-11 | -1.125E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.25 | mm | 0.025 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.4 | mm | 0.0672 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.73 | mm | 0.174 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.52 | mm | 0.0922 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.15 | mm | 0.0972 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.38 | mm | 0.107 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9.32 | mm | 0.0746 | printed | TABLE-US-00015 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -9.45 | mm | 0.0756 | printed | TABLE-US-00015 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 46.63 | mm | 0.373 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
