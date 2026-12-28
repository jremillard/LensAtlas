# Miniature camera lens, 4 elements, 3.15 mm, f/2.5

- lens: US8314999B1/embodiment-8
- source: US8314999B1
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.15
- f_number: 2.5
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.15 mm at f/2.5, with a half field
of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.094 | air | stop |
| 2 | 1.50685 | 0.546 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.2433 | 0.283 | air | asphere |
| 4 | -1.26977 | 0.403 | 1.632 / 23.4 | element 2, asphere |
| 5 | -2.27177 | 0.423 | air | asphere |
| 6 | 2.27956 | 0.383 | 1.53 / 55.8 | element 3, asphere |
| 7 | 1.37654 | 0.222 | air | asphere |
| 8 | 0.92552 | 0.484 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.0157 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.74097 | 1.63486E-01 | -2.63529E-01 | -1.5821E-02 | -6.60114E-01 | -2.66765E-03 | 0 |
| 3 | -3.44368 | -2.38109E-01 | -2.25746E-01 | -1.01533E-01 | 1.5562E-01 | -4.6703E-02 | 0 |
| 4 | 1.23193 | -5.86586E-02 | 6.01551E-01 | -4.68451E-01 | 1.02049E+00 | 3.60005E-02 | 0 |
| 5 | 3.2973 | 2.21127E-02 | 3.24375E-01 | 4.49278E-02 | -1.43599E-04 | 5.60826E-02 | 0 |
| 6 | -0.680626 | -1.52583E-01 | 2.74188E-02 | -1.14433E-02 | 1.31846E-04 | -7.59174E-03 | -1.09404E-03 |
| 7 | -12.879 | -4.30888E-02 | -5.92926E-03 | 4.68481E-03 | -8.33727E-03 | 2.73149E-03 | -3.8367E-04 |
| 8 | -1.24159 | -6.48643E-01 | 5.6262E-01 | -3.54887E-01 | 1.21486E-01 | -1.96761E-02 | 1.20104E-03 |
| 9 | -2.29578 | -3.39293E-01 | 2.4556E-01 | -1.20469E-01 | 3.02042E-02 | -3.82089E-03 | 2.24082E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.15 | mm | 0.0126 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.4 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.69 | mm | 0.0615 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.88 | mm | 0.055 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
