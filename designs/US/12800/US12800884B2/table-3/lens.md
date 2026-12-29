# Camera lens, 3 elements, 18.61 mm

- lens: US12800884B2/table-3
- source: US12800884B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.61
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 18.61 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4946 | 1.5 | 1.535 / 55.73 | element 1, asphere |
| 2 | 24.9858 | 0.8 | air | asphere |
| 3 | infinity | 3 | 1.717 / 29.5 |  |
| 4 | infinity | 3.3 | 1.717 / 29.5 |  |
| 5 | infinity | 2 | air |  |
| 6 | -47.635 | 1 | 1.544 / 55.99 | element 2, asphere |
| 7 | -5.9554 | 0.7 | air | stop, asphere |
| 8 | -4.6803 | 1 | 1.639 / 23.49 | element 3, asphere |
| 9 | -7.2662 | 11 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 2.2406 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.5528E-05 | -1.3505E-06 | -4.0319E-08 | 0 |
| 2 | 0 | 6.285E-05 | 1.3454E-06 | 6.3285E-08 | 0 |
| 6 | 0 | -2.8941E-05 | 1.186E-05 | 8.4266E-07 | -4.2724E-07 |
| 7 | 0 | -2.0255E-06 | -1.2545E-05 | -9.3667E-07 | 4.3281E-07 |
| 8 | 0 | 2.7047E-05 | 1.9673E-05 | 3.5298E-06 | 3.3037E-07 |
| 9 | 0 | -5.21E-06 | -7.4473E-06 | 3.0452E-07 | 5.7464E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.61 | mm | 0.0744 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 38.321 | mm | 0.307 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.407 | mm | 0.0993 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.229 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the patent prints ImgH = 7.15 and calls it the height of the imaging plane. The rays in its
  drawings end much closer to the axis, so it is not used as the image height.
