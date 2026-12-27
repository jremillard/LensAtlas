# Camera lens, 7 elements, 14.186 mm

- lens: US11650397B2/table-9
- source: US11650397B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.186
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 14.186 mm.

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
| 1 | 73.449 | 2.59 | 1.773 / 49.62 | element 1 |
| 2 | 13.367 | 9.679 | air |  |
| 3 | -21.099 | 6.296 | 1.835 / 42.72 | element 2 |
| 4 | -27.339 | 12.933 | air |  |
| 5 | 70.821 | 4.826 | 1.835 / 42.72 | element 3 |
| 6 | -70.821 | 5.42 | air |  |
| 7 | infinity | 5.435 | air | stop |
| 8 | 19.439 | 6.942 | 1.497 / 81.56 | element 4, asphere |
| 9 | -30.51 | 2.682 | air | asphere |
| 10 | -94.519 | 2.5 | 1.808 / 22.76 | element 5 |
| 11 | 21.323 | 2.469 | air |  |
| 12 | 25.687 | 6.178 | 1.593 / 68.62 | element 6 |
| 13 | -62.987 | 9.45 | air |  |
| 14 | -72.856 | 6 | 1.77 / 49.35 | element 7 |
| 15 | -120 | 0.5 | air | asphere |
| 16 | infinity | 1.1 | 1.517 / 64.17 | asphere |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 1.1 | 1.517 / 64.17 |  |
| 19 | infinity | 3.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.772 | 6.35E-06 | 2.83E-08 | 0 | 0 |
| 9 | -3.47 | 2.19E-05 | -3.1E-08 | 0 | 0 |
| 15 | 0 | -5.36E-05 | -3.43E-07 | -1.03E-09 | -2.78E-12 |
| 16 | 0 | -3.3E-05 | -4.21E-07 | 6.41E-10 | 1.35E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.186 | mm | 0.0567 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.558 | mm | 0.172 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -204.707 | mm | 1.64 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.086 | mm | 0.345 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.042 | mm | 0.2 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.324 | mm | 0.171 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 31.599 | mm | 0.253 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -255.117 | mm | 2.04 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 6.589 | mm | 0.0264 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 6.08324). The patent means something else, or the number was misread.
