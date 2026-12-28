# Miniature camera lens, 6 elements, 3.94 mm, f/2.05

- lens: US9958645B2/embodiment-4
- source: US9958645B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.05
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.94 mm at f/2.05, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.336 | air | stop |
| 2 | 1.419 | 0.568 | 1.544 / 56 | element 1, asphere |
| 3 | 5.912 | 0.068 | air | asphere |
| 4 | 12.327 | 0.23 | 1.639 / 23.3 | element 2, asphere |
| 5 | 3.26 | 0.248 | air | asphere |
| 6 | 3.264 | 0.286 | 1.544 / 56 | element 3, asphere |
| 7 | 7.595 | 0.419 | air | asphere |
| 8 | -2.189 | 0.3 | 1.639 / 23.3 | element 4, asphere |
| 9 | -2.846 | 0.06 | air | asphere |
| 10 | 2.243 | 0.35 | 1.544 / 56 | element 5, asphere |
| 11 | 2.653 | 0.329 | air | asphere |
| 12 | 3.12 | 0.641 | 1.535 / 55.8 | element 6, asphere |
| 13 | 1.747 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.43092 | 1.4762E-02 | -2.7778E-02 | 1.9872E-01 | -5.2291E-01 | 6.0108E-01 | -2.9286E-01 | 0 |
| 3 | -52.311 | -2.5802E-01 | 6.4625E-01 | -1.0781E+00 | 1.3302E+00 | -1.1583E+00 | 4.1091E-01 | 0 |
| 4 | 90 | -4.6613E-01 | 1.4658E+00 | -2.6664E+00 | 3.4372E+00 | -2.7174E+00 | 9.2656E-01 | 0 |
| 5 | -23.461 | -2.1056E-01 | 8.917E-01 | -1.3593E+00 | 1.2343E+00 | -3.5023E-01 | -8.4304E-02 | 0 |
| 6 | -88.464 | 9.3263E-02 | -9.1297E-01 | 2.4522E+00 | -4.1444E+00 | 3.8664E+00 | -1.3882E+00 | 0 |
| 7 | -89.854 | -8.4412E-02 | 1.374E-01 | -9.4172E-01 | 2.3015E+00 | -3.0055E+00 | 2.0962E+00 | -5.4856E-01 |
| 8 | 0.63263 | 9.3045E-02 | 3.9415E-02 | -2.433E-01 | 2.5931E-01 | -1.4991E-01 | 3.9969E-02 | 0 |
| 9 | -14.409 | -7.4113E-02 | 3.4113E-02 | 1.1347E-02 | -2.4556E-02 | 1.9008E-02 | -6.3702E-03 | 5.0668E-04 |
| 10 | -10.223 | 5.7424E-02 | -2.8407E-01 | 3.2021E-01 | -2.6921E-01 | 1.4668E-01 | -4.4694E-02 | 5.6531E-03 |
| 11 | -24.813 | 1.3482E-01 | -2.6768E-01 | 2.077E-01 | -1.0762E-01 | 3.537E-02 | -6.5465E-03 | 5.1355E-04 |
| 12 | -1.499 | -2.9507E-01 | 1.548E-01 | -6.8355E-02 | 2.3769E-02 | -5.0409E-03 | 5.6232E-04 | -2.5396E-05 |
| 13 | -1.1551 | -2.5917E-01 | 1.4473E-01 | -7.0502E-02 | 2.3067E-02 | -4.479E-03 | 4.5982E-04 | -1.905E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.01 | mm | 0.0561 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.28 | mm | 0.0822 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.07 | mm | 0.145 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.5 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.87 | mm | 0.071 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
