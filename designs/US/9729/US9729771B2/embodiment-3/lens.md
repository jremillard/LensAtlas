# Miniature camera lens, 3 elements, 2.411 mm

- lens: US9729771B2/embodiment-3
- source: US9729771B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.411
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.411 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.84 | 0.468 | 1.535 / 56.07 | element 1, asphere |
| 2 | 2.272 | 0.148 | air | asphere |
| 3 | infinity | 0.277 | air | stop |
| 4 | -1.157 | 0.349 | 1.643 / 22.47 | element 2, asphere |
| 5 | -1.968 | 0.221 | air | asphere |
| 6 | 1.152 | 0.559 | 1.544 / 56.09 | element 3, asphere |
| 7 | 1.338 | 0.123 | air | asphere |
| 8 | infinity | 0.21 | air |  |
| 9 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.12211 | -6.4332E-04 | -2.5803E-02 | 1.0019E+00 | -4.2381E+00 | 9.9192E+00 | -1.1792E+01 | 8.8741E+00 |
| 2 | 14.545 | -9.8719E-02 | 2.6325E+00 | -5.881E+01 | 5.7565E+02 | -3.001E+03 | 7.9193E+03 | -8.5158E+03 |
| 4 | 0.85381 | -7.8191E-01 | -8.4994E-01 | 3.0341E+01 | -3.1198E+02 | 1.4564E+03 | -2.8977E+03 | 1.3559E+03 |
| 5 | 0.44899 | -1.6931E+00 | 5.8514E+00 | -1.6704E+01 | 2.7766E+01 | -5.4662E+00 | -2.5982E+01 | 1.4309E+01 |
| 6 | -14.41 | -7.9092E-01 | 4.9829E-01 | 2.9354E-01 | -3.1529E-01 | -9.6693E-02 | 1.6701E-01 | -4.4371E-02 |
| 7 | -3.6109 | -5.1989E-01 | 4.2452E-01 | -3.1244E-01 | 1.427E-01 | -2.7621E-02 | -3.1187E-03 | 1.345E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4114 | mm | 0.00965 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.232 | mm | 0.0179 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.221 | mm | 0.0418 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.36 | mm | 0.0589 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
