# Camera lens, 7 elements, 14.268 mm

- lens: US11650397B2/table-3
- source: US11650397B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.268
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 14.268 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.561 | 2.518 | 1.773 / 49.62 | element 1 |
| 2 | 13.565 | 9.077 | air |  |
| 3 | -27.214 | 5.9 | 1.835 / 42.72 | element 2 |
| 4 | -42.497 | 15.027 | air |  |
| 5 | 61.159 | 4.691 | 1.804 / 46.5 | element 3 |
| 6 | -61.159 | 7.788 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | 19.14 | 6.496 | 1.497 / 81.56 | element 4, asphere |
| 9 | -35.374 | 3.858 | air | asphere |
| 10 | -96.821 | 2.55 | 1.808 / 22.76 | element 5 |
| 11 | 18.101 | 4.458 | air |  |
| 12 | 26.191 | 7.327 | 1.593 / 68.62 | element 6 |
| 13 | -29.622 | 8.772 | air |  |
| 14 | -42.943 | 3.05 | 1.756 / 45.59 | element 7 |
| 15 | -120 | 0.5 | air | asphere |
| 16 | infinity | 1.1 | 1.517 / 64.17 | asphere |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 1.1 | 1.517 / 64.17 |  |
| 19 | infinity | 3.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.772 | 5.01E-06 | 3.53E-08 | 0 | 0 |
| 9 | -3.47 | 2.8E-05 | -3.4E-08 | 0 | 0 |
| 15 | 0 | -8.19E-05 | -1.97E-07 | -7.33E-10 | 1.23E-11 |
| 16 | 0 | -8.14E-05 | -3.05E-07 | 1.95E-09 | 4.71E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.268 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.935 | mm | 0.183 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -109.963 | mm | 0.88 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 38.686 | mm | 0.309 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.014 | mm | 0.208 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.686 | mm | 0.149 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 24.653 | mm | 0.197 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -90.051 | mm | 0.72 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 6.588 | mm | 0.0264 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 6.09733). The patent means something else, or the number was misread.
