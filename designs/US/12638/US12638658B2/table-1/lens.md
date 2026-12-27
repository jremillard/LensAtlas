# Camera lens, 5 elements, 30.9 mm

- lens: US12638658B2/table-1
- source: US12638658B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 5 elements and 10 aspheric surfaces. The focal length is 30.9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.841 | 1.723 / 29.5 |  |
| 2 | infinity | 2.841 | 1.723 / 29.5 |  |
| 3 | infinity | 2.524 | air |  |
| 4 | 8.738 | 1.548 | 1.534 / 55.7 | element 1, asphere |
| 5 | -31.095 | 0.213 | air | asphere |
| 6 | 140.843 | 0.8 | 1.615 / 26 | element 2, asphere |
| 7 | 11.25 | 9.35 | air | asphere |
| 8 | 7.261 | 1.098 | 1.671 / 19.2 | element 3, asphere |
| 9 | 19.869 | 0.3 | air | asphere |
| 10 | 32.049 | 1.181 | 1.615 / 26 | element 4, asphere |
| 11 | 4.391 | 0.249 | air | asphere |
| 12 | 7.266 | 0.869 | 1.546 / 56.1 | element 5, asphere |
| 13 | 13.124 | 1 | air | asphere |
| 14 | infinity | 0.2 | 1.55 / 30 |  |
| 15 | infinity | 0.7 | 1.333 / 90 |  |
| 16 | infinity | 0.1 | 1.55 / 30 |  |
| 17 | infinity | 8 | air |  |
| 18 | infinity | 0.11 | 1.519 / 64.2 |  |
| 19 | infinity | 2.762 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.737 | 3.729E-05 | -1.321E-07 | -7.755E-08 | -3.133E-11 | -2.28E-12 | -2.11E-13 | -2.094E-14 |
| 5 | -4.266 | 1.439E-04 | -1.491E-06 | -1.191E-07 | -8.856E-11 | -6.24E-12 | -3.167E-13 | 6.563E-15 |
| 6 | -86.696 | -2.448E-04 | 8.942E-06 | 3.365E-08 | 1.123E-11 | 5.686E-13 | -5.776E-14 | -5.572E-14 |
| 7 | -0.627 | -4.43E-04 | 5.76E-06 | -4.768E-08 | 1.637E-10 | -7.687E-13 | -6.511E-13 | -1.804E-13 |
| 8 | -0.588 | -3.838E-04 | 6.445E-06 | -2.24E-07 | 4.713E-09 | 6.781E-10 | -2.19E-11 | -3.707E-14 |
| 9 | 15.691 | -5.397E-04 | 3.382E-05 | -4.984E-07 | 1.08E-09 | 1.17E-09 | 1.315E-11 | 4.003E-13 |
| 10 | 84.47 | -4.376E-04 | -1.8E-05 | -3.249E-06 | 1.132E-09 | 2.708E-10 | 1.969E-12 | 2.899E-13 |
| 11 | -0.802 | -7.341E-04 | 3.249E-06 | -1.648E-05 | 1.142E-09 | 1.417E-10 | -1.886E-12 | -6.327E-12 |
| 12 | -2.134 | -1.4E-03 | 2.984E-06 | -5.628E-06 | -3.223E-10 | 3.002E-11 | 7.095E-12 | 1.507E-12 |
| 13 | -34.05 | -3.155E-04 | -8.303E-05 | -3.425E-05 | -2.509E-09 | -2.136E-10 | 8.87E-12 | 5.04E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.941 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.928 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.484 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.411 | mm | 0.0673 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 28.302 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.873 | mm | 0.0435 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 12.5649). The patent means something else, or the number was misread.
