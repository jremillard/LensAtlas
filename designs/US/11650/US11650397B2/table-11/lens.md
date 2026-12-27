# Camera lens, 7 elements, 14.11 mm

- lens: US11650397B2/table-11
- source: US11650397B2
- example: Table 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.11
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 14.11 mm.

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
| 1 | 69.503 | 1.5 | 1.773 / 49.62 | element 1 |
| 2 | 12.132 | 6.891 | air |  |
| 3 | -19.552 | 6.214 | 1.835 / 43.13 | element 2 |
| 4 | -27.113 | 3.304 | air |  |
| 5 | 52.797 | 3.324 | 1.835 / 43.13 | element 3 |
| 6 | -55.126 | 9.687 | air |  |
| 7 | infinity | 2.811 | air | stop |
| 8 | 17.961 | 5.432 | 1.553 / 71.68 | element 4, asphere |
| 9 | -23.868 | 1.423 | air | asphere |
| 10 | -101.211 | 1.5 | 1.808 / 22.76 | element 5 |
| 11 | 19.934 | 6.972 | air |  |
| 12 | 20.272 | 6.096 | 1.619 / 63.85 | element 6 |
| 13 | -34.491 | 5.846 | air |  |
| 14 | -22.863 | 3 | 1.81 / 40.95 | element 7 |
| 15 | -120 | 0.5 | air | asphere |
| 16 | infinity | 0.5 | 1.517 / 64.17 | asphere |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.17 |  |
| 19 | infinity | 4.006 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.772 | 4.99E-08 | 6.95E-09 | 0 | 0 |
| 9 | -3.47 | 2.45E-05 | -5.69E-08 | 0 | 0 |
| 15 | 0 | -9.06E-05 | -2.41E-07 | 1.27E-09 | 8.58E-12 |
| 16 | 0 | -4.84E-05 | -3.36E-07 | 2.69E-09 | -4.94E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.11 | mm | 0.0564 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.245 | mm | 0.154 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -134.125 | mm | 1.07 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.756 | mm | 0.262 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.421 | mm | 0.155 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.495 | mm | 0.164 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.55 | mm | 0.172 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -35.358 | mm | 0.283 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 6.006 | mm | 0.024 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 5.52785). The patent means something else, or the number was misread.
