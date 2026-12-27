# Camera lens, 7 elements, 14.189 mm

- lens: US11650397B2/table-7
- source: US11650397B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.189
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 14.189 mm.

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
| 1 | 73.796 | 2.549 | 1.773 / 49.62 | element 1 |
| 2 | 13.356 | 9.898 | air |  |
| 3 | -21.157 | 6.31 | 1.835 / 42.72 | element 2 |
| 4 | -27.375 | 12.715 | air |  |
| 5 | 74.491 | 4.79 | 1.835 / 42.72 | element 3 |
| 6 | -74.491 | 5.794 | air |  |
| 7 | infinity | 4.847 | air | stop |
| 8 | 19.719 | 6.925 | 1.497 / 81.56 | element 4, asphere |
| 9 | -30.988 | 3.171 | air | asphere |
| 10 | -121.884 | 2.5 | 1.808 / 22.76 | element 5 |
| 11 | 20.397 | 1.792 | air |  |
| 12 | 25.066 | 6.017 | 1.593 / 68.62 | element 6 |
| 13 | -67.459 | 10.091 | air |  |
| 14 | -86.229 | 6 | 1.77 / 49.35 | element 7 |
| 15 | -120 | 0.5 | air | asphere |
| 16 | infinity | 1.1 | 1.517 / 64.17 | asphere |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 1.1 | 1.517 / 64.17 |  |
| 19 | infinity | 3.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.772 | 4.69E-06 | 2.63E-08 | 0 | 0 |
| 9 | -3.47 | 1.96E-05 | -2.34E-08 | 0 | 0 |
| 15 | 0 | -5.35E-05 | -3.29E-07 | -9.15E-10 | -4.88E-12 |
| 16 | 0 | -3.68E-05 | -3.84E-07 | 3.62E-10 | 1.79E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.189 | mm | 0.0568 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.505 | mm | 0.172 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -207.282 | mm | 1.66 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 45.278 | mm | 0.362 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.393 | mm | 0.203 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.454 | mm | 0.172 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 31.594 | mm | 0.253 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -431.523 | mm | 3.45 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 6.588 | mm | 0.0264 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 6.08355). The patent means something else, or the number was misread.
