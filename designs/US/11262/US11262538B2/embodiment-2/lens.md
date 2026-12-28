# Wide-angle lens, 7 elements, 0.71 mm, f/2.22

- lens: US11262538B2/embodiment-2
- source: US11262538B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.71
- f_number: 2.22
- half_field_deg: 78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing unit and electronic device". It has 7 elements and 12 aspheric surfaces. The focal
length is 0.71 mm at f/2.22, with a half field of 78 degrees.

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
- Half field: 78.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.992 | 1.01 | 1.603 / 60.7 | element 1, asphere |
| 2 | 7.572 | 0.408 | air | asphere |
| 3 | 2.908 | 0.802 | 1.53 / 55.8 | element 2, asphere |
| 4 | 0.876 | 3.325 | air | asphere |
| 5 | -4.249 | 0.935 | 1.53 / 55.8 | element 3, asphere |
| 6 | 4.135 | 0.088 | air | asphere |
| 7 | 2.404 | 1.047 | 1.65 / 21.5 | element 4, asphere |
| 8 | -2.396 | 0.149 | air | asphere |
| 9 | infinity | 0.01 | air | stop |
| 10 | 3.581 | 0.412 | 1.669 / 19.4 | element 5, asphere |
| 11 | 0.719 | 0.03 | 1.485 / 53.2 | element 6, asphere |
| 12 | 0.585 | 2.94 | 1.544 / 55.9 | element 7, asphere |
| 13 | -1.059 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 10.772 | 8.1502E-03 | -6.4687E-04 | 1.5937E-05 | -5.535E-08 | -1.6985E-09 |
| 2 | 2.0539 | 2.821E-03 | -7.8739E-04 | 4.3054E-05 | -9.583E-07 | 0 |
| 3 | -1.5884 | -9.0289E-03 | 4.3437E-04 | -1.8229E-05 | 4.5414E-07 | 0 |
| 4 | -0.91235 | -1.8929E-02 | 3.8328E-02 | -1.569E-02 | 1.4004E-03 | 0 |
| 5 | 8.7447 | -8.3548E-03 | -4.1704E-03 | -1.8658E-02 | 1.03E-02 | 0 |
| 6 | -99 | -7.8925E-02 | -1.0988E-01 | 1.0334E-01 | -2.8802E-02 | 0 |
| 7 | -19.491 | 7.4426E-02 | -1.3515E-02 | 7.3414E-03 | 0 | 0 |
| 8 | -8.6809 | 4.5273E-01 | -5.3492E-01 | 1.3573E+00 | -1.8142E+00 | 9.1796E-01 |
| 10 | 25.863 | 4.2463E-01 | -9.0549E-01 | 1.7149E+00 | -2.345E+00 | 0 |
| 11 | -0.54853 | -3.488E-01 | 5.5311E-01 | 9.1233E-01 | -1.2407E+00 | 0 |
| 12 | -1.6199 | -6.2951E-01 | 2.3002E+00 | -1.5378E+00 | 2.2341E-01 | 0 |
| 13 | -3.589 | 2.5691E-02 | 4.2113E-02 | -2.8952E-02 | 9.9568E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.71 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.21 | mm | 0.162 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.43 | mm | 0.0114 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
