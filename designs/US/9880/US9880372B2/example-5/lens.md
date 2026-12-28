# Wide-angle lens, 5 elements, 3.05 mm, f/2.44

- lens: US9880372B2/example-5
- source: US9880372B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- f_number: 2.44
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.05 mm at f/2.44, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.017 | air | stop |
| 2 | 2.474 | 0.533 | 1.535 / 56.16 | element 1, asphere |
| 3 | -3.138 | 0.238 | air | asphere |
| 4 | -1.794 | 0.244 | 1.614 / 25.58 | element 2, asphere |
| 5 | -11.347 | 0.082 | air | asphere |
| 6 | 10.434 | 0.299 | 1.544 / 55.57 | element 3, asphere |
| 7 | -13.62 | 0.183 | air | asphere |
| 8 | -2.773 | 0.435 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.995 | 0.421 | air | asphere |
| 10 | 3.276 | 0.455 | 1.535 / 56.16 | element 5, asphere |
| 11 | 0.922 | 0.37 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.109E-01 | -1.393E-01 | 1.383E-02 | -6.947E-01 | 2.516E-01 | 0 | 0 |
| 3 | 0 | -2.716E-01 | -9.857E-02 | 1.198E-01 | -1.389E-01 | 2.724E-01 | -5.679E-01 | 0 |
| 4 | 0 | -2.814E-01 | 4.345E-01 | 9.541E-02 | -8.646E-02 | -2.537E-01 | 1.48E-01 | 0 |
| 5 | 0 | -1.427E-01 | 2.745E-01 | 2.053E-02 | -2.779E-01 | 1.532E-01 | -3.808E-02 | 0 |
| 6 | 0 | -1.275E-01 | -3.301E-02 | 2.281E-01 | -1.818E-01 | 5.137E-02 | -1.413E-02 | 0 |
| 7 | 0 | -1.297E-01 | 4.059E-02 | 1.561E-02 | 5.678E-03 | -7.109E-04 | 3.141E-03 | 0 |
| 8 | 0 | 2.882E-02 | 1.436E-02 | 5.927E-04 | 2.628E-03 | 5.265E-04 | -2.717E-03 | 0 |
| 9 | -0.8525 | 2.302E-01 | -1.341E-01 | 1.206E-01 | -5.324E-02 | 1.427E-02 | 3.938E-03 | -3.148E-03 |
| 10 | 0 | -1.68E-01 | 4.289E-02 | -2.504E-02 | 1.249E-02 | -3.042E-03 | 4.838E-04 | -4.713E-05 |
| 11 | -4.018 | -9.001E-02 | 3.44E-02 | -1.217E-02 | 3.018E-03 | -5.148E-04 | 5.112E-05 | -2.124E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.13 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.0 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
