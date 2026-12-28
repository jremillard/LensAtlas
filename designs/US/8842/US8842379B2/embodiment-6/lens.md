# Wide-angle lens, 4 elements, 1.54 mm, f/2.35

- lens: US8842379B2/embodiment-6
- source: US8842379B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.54
- f_number: 2.35
- half_field_deg: 48.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.54 mm at f/2.35, with a half field of
48.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.048 | 0.509 | 1.64 / 23.3 | element 1, asphere |
| 2 | 0.634 | 0.311 | air | asphere |
| 3 | infinity | 0.005 | air | stop |
| 4 | 2.426 | 0.69 | 1.535 / 56.3 | element 2, asphere |
| 5 | -0.62 | 0.128 | air | asphere |
| 6 | -0.283 | 0.265 | 1.64 / 23.3 | element 3, asphere |
| 7 | -0.712 | 0.03 | air | asphere |
| 8 | 0.556 | 0.6 | 1.535 / 56.3 | element 4, asphere |
| 9 | 3.552 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -5.6462 | 6.9622E-01 | -7.4138E-01 | 1.2733E+00 | -8.0836E-01 | 4.9308E-02 |
| 2 | 0.36001 | 1.6692E-01 | -7.957E-02 | -9.6382E-01 | -4.9709E+01 | -2.9597E-11 |
| 4 | -20 | -2.9742E-01 | -3.0611E-02 | -3.1197E+01 | 1.494E+02 | -9.4633E-11 |
| 5 | -1.6136 | 2.6693E-02 | -2.4527E+00 | -1.0235E+00 | 5.5269E+00 | 4.8196E-10 |
| 6 | -2.7366 | -4.5828E-01 | 2.391E+00 | -3.0424E+00 | 7.8932E+00 | -9.6186E+00 |
| 7 | -0.82406 | 4.1018E-01 | -3.182E-01 | 2.5885E+00 | -2.151E+00 | 1.6941E-02 |
| 8 | -6.3174 | -5.2876E-02 | 5.4049E-02 | -5.9027E-02 | 2.4E-02 | -4.2745E-03 |
| 9 | 3 | -1.3048E-01 | 1.2724E-01 | -1.0239E-01 | 3.4643E-02 | -4.8723E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.54 | mm | 0.00616 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.82 | mm | 0.0386 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.97 | mm | 0.00776 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.15 | mm | 0.0092 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
