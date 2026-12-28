# Camera lens, 8 elements, 1 mm, f/3

- lens: US7079325B2/example-4
- source: US7079325B2
- example: Example 4, TABLE-US-00014 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 8 elements and 6
aspheric surfaces. The focal length is 1 mm at f/3.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.916 | 0.066 | 1.84666 / 23.82 | element 1, asphere |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 1.531 | 1.84666 / 23.82 |  |
| 4 | infinity | 0.306 | air |  |
| 5 | -2.041 | 0.163 | 1.50371 / 68.17 | element 2, asphere |
| 6 | 5.39 | 0.061 | air | asphere |
| 7 | 4.239 | 0.545 | 1.84666 / 23.82 | element 3 |
| 8 | -5.046 | 2.9 | air |  |
| 9 | infinity | 0.79 | air | stop |
| 10 | 1.271 | 0.668 | 1.61648 / 57.91 | element 4 |
| 11 | -3.813 | 0.143 | 1.84875 / 31.94 | element 5 |
| 12 | 6.235 | 0.253 | air |  |
| 13 | 2.775 | 0.323 | 1.80178 / 24.7 | element 6 |
| 14 | 1.132 | 0.02 | air |  |
| 15 | 0.864 | 0.255 | 1.522 / 52.2 | element 7, asphere |
| 16 | 1.896 | 0.139 | air | asphere |
| 17 | 2.494 | 0.239 | 1.48749 / 70.44 | element 8, asphere |
| 18 | -14.942 | 1.189 | air |  |
| 19 | infinity | 0.297 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.097 | air |  |
| 21 | infinity | 0.116 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.426E-01 | -4.604E-02 | 1.691E-02 | -1.35E-03 | 0 |
| 5 | 0 | -6.456E-01 | 1.058E+00 | -1.061E+00 | 2.821E-01 | 0 |
| 6 | 0 | -4.417E-01 | 1.085E+00 | -1.249E+00 | 5.565E-01 | 0 |
| 15 | 0 | -3.747E-02 | -5.156E-01 | 1.247E+00 | -4.456E+00 | -9.748E-01 |
| 16 | 0 | 3.08E-01 | -6.655E-01 | 4.476E+00 | -1.63E+01 | 1.438E+01 |
| 17 | 0 | -1.16E-02 | 1.484E-01 | -5.328E-01 | 8.979E-01 | -5.624E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Image height 0.57 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
