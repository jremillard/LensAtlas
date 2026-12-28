# Camera lens, 5 elements, 10.66 mm, f/2.6

- lens: US10545315B2/embodiment-3
- source: US10545315B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.66
- f_number: 2.6
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.66 mm at f/2.6, with a half field of 15.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.79 | air | stop |
| 2 | 2.73 | 1.472 | 1.545 / 56.1 | element 1, asphere |
| 3 | 116.07 | 0.105 | air | asphere |
| 4 | -12.093 | 0.35 | 1.65 / 21.5 | element 2, asphere |
| 5 | 5.065 | 0.5 | air | asphere |
| 6 | infinity | 0.465 | air |  |
| 7 | 3.596 | 1.147 | 1.661 / 20.3 | element 3, asphere |
| 8 | 16.427 | 0.325 | air | asphere |
| 9 | -8.24 | 0.35 | 1.65 / 21.5 | element 4, asphere |
| 10 | 96.88 | 1.424 | air | asphere |
| 11 | -5.528 | 0.369 | 1.544 / 56 | element 5, asphere |
| 12 | -19.635 | 1.41 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 1.748 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11192 | -2.4039E-03 | -1.6877E-04 | 1.7397E-06 | -1.0874E-04 | 3.556E-05 | -4.8703E-06 | 0 |
| 3 | 99 | 9.0957E-04 | -2.4411E-03 | 2.5999E-03 | -1.4785E-03 | 3.0961E-04 | -2.1629E-05 | 0 |
| 4 | 32.676 | 3.5776E-02 | -1.5527E-02 | 8.7099E-03 | -3.3283E-03 | 5.6853E-04 | -2.9162E-05 | 0 |
| 5 | -2.6508 | 3.7183E-02 | -8.5438E-03 | 3.284E-03 | 8.0673E-04 | -9.4958E-04 | 1.6947E-04 | 0 |
| 7 | 0.022456 | -1.8518E-02 | 2.2959E-03 | -1.3568E-03 | 2.0251E-03 | -8.1672E-04 | 9.1456E-05 | 0 |
| 8 | 15.454 | -7.3697E-02 | 3.7837E-03 | 1.9443E-02 | -1.1253E-02 | 2.5222E-03 | -2.0948E-04 | 0 |
| 9 | -88.33 | -7.4618E-03 | 2.7355E-02 | -2.7695E-02 | 2.1637E-02 | -1.3512E-02 | 4.3687E-03 | -5.2847E-04 |
| 10 | 99 | 9.3335E-02 | 1.6385E-02 | -2.1821E-02 | 5.9019E-03 | -3.2238E-03 | 1.9042E-03 | -3.504E-04 |
| 11 | -1.1384 | 1.3864E-02 | -2.1183E-03 | -2.8341E-03 | 2.6159E-03 | -1.0303E-03 | 2.0047E-04 | -1.4683E-05 |
| 12 | -75.35 | -2.9684E-03 | -3.4395E-03 | 3.3512E-04 | 3.5944E-05 | 1.9237E-05 | -1.6377E-05 | 2.5465E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.66 | mm | 0.0426 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.11 | mm | 0.0409 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.73 | mm | 0.0538 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.66 | mm | 0.0933 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.27 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
