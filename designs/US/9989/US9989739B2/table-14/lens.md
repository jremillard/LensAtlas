# Wide-angle lens, 7 elements, 3.415 mm, f/1.4

- lens: US9989739B2/table-14
- source: US9989739B2
- example: Table 14, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.415
- f_number: 1.4
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 6 aspheric surfaces. The focal length is 3.415 mm at f/1.4,
with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.60059261 | 2.268 | 1.517 / 64.2 | element 1 |
| 2 | 11.71672954 | 6.388 | air |  |
| 3 | 171.0954506 | 1.964 | 1.497 / 81.61 | element 2 |
| 4 | 7.542232659 | 6.369 | air |  |
| 5 | 52.34105639 | 14.822 | 1.65 / 21.4 | element 3, asphere |
| 6 | 115.2784842 | 0.372 | air | asphere |
| 7 | infinity | -0.298 | air | stop |
| 8 | 13.34041502 | 6.284 | 1.565 / 58 | element 4, asphere |
| 9 | -7.823577101 | 0.05 | air | asphere |
| 10 | -13.79655709 | 0.311 | 2.003 / 19.32 | element 5 |
| 11 | -31.49346647 | 0.05 | air |  |
| 12 | 13.57241391 | 3.966 | 1.497 / 81.61 | element 6 |
| 13 | -11.42685394 | 0.05 | air |  |
| 14 | 5.229260911 | 1.884 | 1.607 / 26.6 | element 7, asphere |
| 15 | 3.577457521 | 1.3 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 3.886 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -49.38964 | 2.685188E-05 | 8.272251E-07 | -3.432431E-08 | 7.664126E-10 |
| 6 | 9.265141 | -1.002209E-04 | 4.024805E-05 | -2.339853E-06 | 6.628E-08 |
| 8 | -20.36229 | 2.806958E-04 | -1.284551E-05 | -1.114095E-06 | 2.122999E-08 |
| 9 | -0.6483023 | -4.918573E-04 | 1.049845E-05 | -4.038131E-07 | 5.599597E-10 |
| 14 | -2.26767 | 2.079464E-04 | -5.646389E-05 | -2.861516E-08 | 8.797136E-09 |
| 15 | -1.812224 | 2.291781E-03 | -1.231838E-04 | 2.076613E-06 | 3.228268E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4146 | mm | 0.0137 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.879 | mm | 0.215 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.903 | mm | 0.127 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 133.792 | mm | 1.07 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.748 | mm | 0.078 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -24.478 | mm | 0.196 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.148 | mm | 0.105 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -32.668 | mm | 0.261 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 134.97), `f_element5` (calculated -24.6963): element
  focal lengths are computed at the 555 nm reference wavelength, the printed indices are d-line
  values (about 1% difference for high-dispersion material).
