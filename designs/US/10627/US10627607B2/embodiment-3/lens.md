# Miniature camera lens, 8 elements, 2.18 mm

- lens: US10627607B2/embodiment-3
- source: US10627607B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus including the same". It has 8 elements and 16 aspheric surfaces. The focal
length is 2.18 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 261.414 | 1.066 | 1.5441 / 56.09 | element 1, asphere |
| 2 | 4.284 | 3.564 | air | asphere |
| 3 | -6.99 | 2.516 | 1.65038 / 21.52 | element 2, asphere |
| 4 | -59.583 | 0.1 | air | asphere |
| 5 | -64.298 | 1.47 | 1.68893 / 31.16 | element 3, asphere |
| 6 | -6.79 | 0.1 | air | asphere |
| 7 | 2.495 | 1.494 | 1.5441 / 56.09 | element 4, asphere |
| 8 | 19.508 | 0.49 | air | asphere |
| 9 | infinity | 0.359 | air | stop in the patent, stop |
| 10 | 10.557 | 0.975 | 1.5441 / 56.09 | element 5, asphere |
| 11 | -2.146 | 0.028 | air | asphere |
| 12 | -1.983 | 0.431 | 1.65038 / 21.52 | element 6, asphere |
| 13 | 14.221 | 0.114 | air | asphere |
| 14 | 5.441 | 0.896 | 1.5348 / 55.71 | element 7, asphere |
| 15 | -3.595 | 0.09 | air | asphere |
| 16 | 3.419 | 0.58 | 1.5348 / 55.71 | element 8, asphere |
| 17 | 1.473 | 0.38 | air | asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.524 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3 | 4.8517E-03 | -2.4714E-04 | 5.9739E-06 | -7.2825E-08 | 3.8452E-10 |
| 2 | -0.6743 | 6.8223E-03 | 3.259E-04 | -4.8115E-05 | -7.3457E-07 | 9.7448E-08 |
| 3 | 0.0325 | 8.2522E-05 | 1.6384E-05 | 7.0619E-07 | 0 | 0 |
| 4 | 0 | 6.1772E-05 | -6.0593E-06 | 0 | 0 | 0 |
| 5 | 25 | 2.3749E-04 | 7.9003E-07 | 0 | 0 | 0 |
| 6 | -5.126 | 1.0485E-05 | -7.8406E-05 | 8.1716E-06 | 0 | 0 |
| 7 | -0.1978 | -1.1562E-03 | -7.9473E-04 | -1.2666E-04 | -1.0597E-04 | 0 |
| 8 | 10.0146 | -5.8055E-03 | -4.3091E-03 | 6.3113E-04 | -3.716E-05 | 0 |
| 10 | -0.3538 | -1.1378E-02 | -5.4709E-03 | 7.5514E-03 | -5.4937E-03 | 0 |
| 11 | 2.124 | -3.8563E-02 | 2.068E-02 | -2.0978E-02 | 7.6189E-03 | 0 |
| 12 | 1.6201 | -1.8633E-02 | 1.1416E-02 | -3.07E-03 | 0 | 0 |
| 13 | 3.1605 | -3.2938E-02 | 1.1555E-02 | -1.8755E-03 | 2.2951E-04 | 0 |
| 14 | 3.8273 | -1.7938E-02 | -1.1994E-02 | 7.8951E-04 | 0 | 0 |
| 15 | -38 | 3.5374E-02 | -2.0558E-02 | 2.4617E-03 | -2.767E-05 | 0 |
| 16 | 0 | -7.6287E-02 | 2.9064E-03 | 1.2543E-03 | -1.1231E-04 | 0 |
| 17 | -6.5482 | -3.006E-02 | 2.4807E-03 | -1.2536E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.98 | mm | 0.0638 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.82 | mm | 0.0866 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.08 | mm | 0.0406 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.18 | mm | 0.0334 | printed | TABLE-US-00005 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.38 | mm | 0.043 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `f_element6` (calculated
  -2.6481). The patent means something else, or the number was misread.
