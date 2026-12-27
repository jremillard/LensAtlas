# Camera lens, 7 elements, 14.257 mm

- lens: US11650397B2/table-1
- source: US11650397B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.257
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 14.257 mm.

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
| 1 | 65.772 | 2.5 | 1.7725 / 49.62 | element 1 |
| 2 | 13.56 | 9.131 | air |  |
| 3 | -25.204 | 6.049 | 1.8348 / 42.72 | element 2 |
| 4 | -35.65 | 15.173 | air |  |
| 5 | 62.362 | 4.599 | 1.8042 / 46.5 | element 3 |
| 6 | -62.362 | 6.918 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | 19.35 | 6.496 | 1.4971 / 81.56 | element 4, asphere |
| 9 | -34.344 | 3.768 | air | asphere |
| 10 | -90.178 | 2.55 | 1.8081 / 22.76 | element 5 |
| 11 | 18.264 | 4.535 | air |  |
| 12 | 26.083 | 7.204 | 1.5928 / 68.62 | element 6 |
| 13 | -31.09 | 8.682 | air |  |
| 14 | -45.976 | 3.05 | 1.7555 / 45.59 | element 7 |
| 15 | -120 | 0.5 | air | asphere |
| 16 | infinity | 1.1 | 1.5168 / 64.17 | asphere |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 19 | infinity | 3.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.77205 | 5.294E-06 | 3.4185E-08 | 0 | 0 |
| 9 | -3.466 | 2.7021E-05 | -3.4495E-08 | 0 | 0 |
| 15 | 0 | -7.9572E-05 | -2.2783E-07 | -9.8448E-10 | 1.3392E-11 |
| 16 | 0 | -7.5011E-05 | -3.6238E-07 | 1.9905E-09 | 5.4521E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.257 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.583 | mm | 0.181 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -139.896 | mm | 1.12 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.421 | mm | 0.315 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.94 | mm | 0.208 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.599 | mm | 0.149 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 25.104 | mm | 0.201 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -100.433 | mm | 0.803 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 6.588 | mm | 0.0264 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 6.08134). The patent means something else, or the number was misread.
