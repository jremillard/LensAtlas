# Miniature camera lens, 5 elements, 2.04 mm, f/2.45

- lens: US8934180B2/embodiment-1
- source: US8934180B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.04
- f_number: 2.45
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.04 mm at f/2.45, with a half field
of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.026 | air | stop |
| 2 | 1.43 | 0.367 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.888 | 0.128 | air | asphere |
| 4 | -2.876 | 0.342 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.588 | 0.138 | air | asphere |
| 6 | -0.735 | 0.248 | 1.64 / 23.3 | element 3, asphere |
| 7 | -1.706 | 0.05 | air | asphere |
| 8 | -1.518 | 0.269 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.067 | 0.03 | air | asphere |
| 10 | 0.678 | 0.437 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.576 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.248 | 9.0074E-02 | -9.3179E-01 | 1.0032E+00 | -1.2715E+01 | 1.5365E+00 | -7.3228E+00 | 0 |
| 3 | -1 | -5.7561E-01 | -1.4779E+00 | 1.371E+00 | -4.3851E+00 | -1.33E+01 | 1.3764E+01 | 0 |
| 4 | 4.2598 | -6.4693E-01 | 4.7392E-01 | -1.4111E+01 | 6.2086E+01 | -1.574E+02 | 1.5389E+02 | 0 |
| 5 | -34.595 | -1.3123E+00 | 4.6237E-01 | -1.3128E+00 | 2.7877E+00 | 8.4249E-01 | -3.116E+00 | 0 |
| 6 | -1.0544 | -1.4946E+00 | 2.94E+00 | -1.5293E+00 | 1.3343E+01 | -3.3164E+01 | 2.4959E+01 | 0 |
| 7 | -1.2247 | -9.8249E-01 | 1.819E+00 | -2.6683E-01 | -6.6958E-01 | 1.2714E+00 | -5.0134E-01 | 0 |
| 8 | -50 | 1.6944E+00 | -6.4711E+00 | 1.5608E+01 | -2.6525E+01 | 2.5118E+01 | -1.0092E+01 | 0 |
| 9 | -1.4881 | 1.7601E+00 | -2.5667E+00 | 1.0363E+00 | 7.5558E-01 | -1.0292E+00 | 4.2377E-01 | -5.4449E-02 |
| 10 | -2.0218 | -1.0091E+00 | 1.6247E+00 | -1.8837E+00 | 1.3356E+00 | -5.4801E-01 | 1.1989E-01 | -1.0671E-02 |
| 11 | -3.522 | -3.9179E-01 | 4.8751E-01 | -4.729E-01 | 2.786E-01 | -9.5102E-02 | 1.6961E-02 | -1.2321E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.04 | mm | 0.00816 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.96 | mm | 0.0477 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.24 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.66 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 13.8137): element is nearly afocal; the radii printed
  to 3 decimals give 13.81, within their rounding of 13.66.
