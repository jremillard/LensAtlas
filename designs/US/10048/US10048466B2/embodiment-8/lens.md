# Wide-angle lens, 6 elements, 2.26 mm, f/2.8

- lens: US10048466B2/embodiment-8
- source: US10048466B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.26
- f_number: 2.8
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 6 aspheric surfaces.
The focal length is 2.26 mm at f/2.8, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.963 | 0.6 | 1.729 / 54.5 | element 1, asphere |
| 2 | 3.741 | 10.203 | air | asphere |
| 3 | -25.971 | 2.373 | 1.634 / 23.8 | element 2, asphere |
| 4 | 77.228 | 0.1 | air | asphere |
| 5 | 5.753 | 4 | 1.847 / 23.8 | element 3 |
| 6 | 4.006 | 0.55 | air |  |
| 7 | 4.36 | 2.231 | 1.754 / 52.3 | element 4, conic |
| 8 | 363.636 | 0.03 | air | conic |
| 9 | infinity | 0.07 | air | stop |
| 10 | 4.953 | 3.564 | 1.62 / 60.3 | element 5 |
| 11 | -4.047 | 0.08 | air |  |
| 12 | -5.503 | 0.76 | 1.66 / 20.4 | element 6, asphere |
| 13 | 11.224 | 1.7 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.2 |  |
| 15 | infinity | 0.906 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -11.383 | -6.7079E-05 | 3.4287E-07 | 0 |
| 2 | -0.52071 | 4.231E-05 | 2.3264E-06 | 0 |
| 3 | -16.15 | 4.8297E-04 | 3.4685E-05 | -1.0111E-06 |
| 4 | -20 | 9.9625E-04 | 4.426E-05 | -8.9563E-07 |
| 7 | -0.34884 | 0 | 0 | 0 |
| 8 | 10 | 0 | 0 | 0 |
| 12 | 4.6965 | -9.825E-03 | 1.1297E-03 | 7.848E-05 |
| 13 | -10.246 | -4.8662E-03 | 1.3558E-03 | -3.8728E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.26 | mm | 0.00904 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.86 | mm | 0.0469 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -30.38 | mm | 0.243 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 313.25 | mm | 2.51 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.84 | mm | 0.0467 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
