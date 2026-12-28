# Miniature camera lens, 5 elements, 5.11 mm, f/2.45

- lens: US10890738B2/embodiment-9
- source: US10890738B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 2.45
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.11 mm at f/2.45, with a half field of 25.5 degrees.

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
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.458 | air | stop |
| 2 | 1.439 | 0.7 | 1.545 / 56.1 | element 1, asphere |
| 3 | 68.33 | 0.115 | air | asphere |
| 4 | 20.684 | 0.22 | 1.614 / 26 | element 2, asphere |
| 5 | 2.666 | 0.214 | air | asphere |
| 6 | infinity | 0.03 | air |  |
| 7 | -100 | 0.23 | 1.66 / 20.4 | element 3, asphere |
| 8 | 5.567 | 0.5 | air | asphere |
| 9 | 4.803 | 0.361 | 1.66 / 20.4 | element 4, asphere |
| 10 | 107.293 | 1.013 | air | asphere |
| 11 | 4.476 | 0.367 | 1.534 / 55.9 | element 5, asphere |
| 12 | 2.064 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.535 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.042787 | -5.9437E-03 | 2.8511E-02 | -4.7358E-02 | 4.192E-02 | -1.1361E-02 | 0 | 0 |
| 3 | 0 | -1.1727E-03 | 4.1966E-02 | -8.9071E-02 | 9.4498E-02 | -4.1221E-02 | 0 | 0 |
| 4 | -71.586 | -7.3354E-02 | 3.8183E-01 | -1.0153E+00 | 1.4882E+00 | -1.1377E+00 | 3.43E-01 | 0 |
| 5 | -39.09 | 1.7107E-01 | -1.0199E-01 | 1.4583E-01 | -2.8564E-02 | 4.0691E-02 | 0 | 0 |
| 7 | -12.326 | -2.3268E-01 | 7.2414E-01 | -1.0458E+00 | 1.0056E+00 | -4.0541E-01 | 0 | 0 |
| 8 | 0 | -1.9162E-01 | 5.7969E-01 | -6.1505E-01 | 3.5653E-01 | 1.7471E-02 | -8.857E-02 | 0 |
| 9 | 0 | -1.3256E-01 | 1.4265E-01 | -5.7001E-02 | 9.339E-03 | 6.0775E-04 | -5.6494E-04 | 0 |
| 10 | -1 | -1.0478E-01 | 1.0431E-01 | -3.6797E-02 | 1.9275E-02 | -9.268E-03 | 1.4323E-03 | 0 |
| 11 | -3.676 | -3.0751E-01 | 1.167E-01 | -1.8428E-02 | 2.7252E-03 | -1.0644E-03 | 3.4872E-04 | -4.7315E-05 |
| 12 | -2.3447 | -2.939E-01 | 1.7489E-01 | -8.8697E-02 | 3.4658E-02 | -9.0387E-03 | 1.3511E-03 | -8.5626E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.01 | mm | 0.0401 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.98 | mm | 0.0638 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.61 | mm | 0.0609 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.58 | mm | 0.0606 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
