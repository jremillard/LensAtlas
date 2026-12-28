# Miniature camera lens, 4 elements, 1.46 mm, f/2.43

- lens: US8941933B2/embodiment-3
- source: US8941933B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.46
- f_number: 2.43
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.46 mm at f/2.43, with a half field of
34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.069 | air | stop |
| 2 | 0.611 | 0.289 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.206 | 0.162 | air | asphere |
| 4 | -1.032 | 0.19 | 1.64 / 23.3 | element 2, asphere |
| 5 | 7.143 | 0.049 | air | asphere |
| 6 | 3.499 | 0.278 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.891 | 0.025 | air | asphere |
| 8 | 0.6 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.375 | 0.589 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.36217 | -2.979E-01 | 0 | -5.213E+00 | 0 | 6.6251E+01 | 0 | -5.7948E+02 |
| 3 | -89.661 | -7.8011E-01 | 0 | -1.6406E+01 | 0 | 1.7737E+02 | 0 | -1.3188E+03 |
| 4 | -71.284 | -1.2439E+01 | 0 | 2.0305E+02 | 0 | -2.7197E+03 | 0 | 2.13E+04 |
| 5 | -3.7749 | -4.9102E+00 | 0 | 3.2751E+01 | 0 | -1.7484E+02 | 0 | 1.0292E+03 |
| 6 | -13.094 | 2.5313E+00 | -6.3514E-02 | -9.5235E+01 | 8.6324E+00 | 1.5624E+03 | -3.3112E+01 | -1.5957E+04 |
| 7 | -34.395 | -2.2225E+00 | 9.2833E-01 | 2.9664E+01 | 2.4825E+00 | -1.8263E+02 | -1.0436E+00 | 4.9381E+02 |
| 8 | -1.3151 | -7.1552E+00 | -1.064E+00 | 3.2872E+01 | 3.8583E-01 | -7.1978E+01 | 1.7382E+00 | 1.9622E+01 |
| 9 | -4.1135 | -3.5321E+00 | 3.8674E-01 | 1.4095E+01 | -6.2086E-01 | -4.585E+01 | -5.1237E-01 | 1.0311E+02 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.6682E+01 | 0 | -6.7329E+01 | 0 | -1.6948E+02 |
| 3 | 0 | -3.8414E+01 | 0 | -2.0392E+02 | 0 | -4.8574E+02 |
| 4 | 0 | -7.1868E+04 | 0 | -1.2992E+02 | 0 | -2.2742E+02 |
| 5 | 0 | -2.069E+03 | 0 | -5.4423E-01 | 0 | 4.7398E+01 |
| 6 | -2.1433E+02 | 9.5165E+04 | 7.5591E+02 | -3.0279E+05 | 5.6855E+03 | 3.841E+05 |
| 7 | -5.1067E+00 | -6.5131E+02 | -1.8647E+01 | 3.3213E+02 | -9.9302E+00 | 1.0331E+02 |
| 8 | 3.5653E+00 | 1.7004E+02 | 2.2482E+00 | -1.9781E+02 | -9.2974E+00 | 1.3075E+01 |
| 9 | 8.4946E-01 | -1.5343E+02 | 1.9711E+00 | 1.2996E+02 | -1.2703E+00 | -4.4791E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.46 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.24 | mm | 0.00992 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.67 | mm | 0.0214 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
