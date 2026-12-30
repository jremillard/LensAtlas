# Miniature camera lens, 3 elements, 1.16 mm, f/2.3

- lens: US9146378B2/example-5
- source: US9146378B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.16
- f_number: 2.3
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 3 elements and 6 aspheric surfaces.
The focal length is 1.16 mm at f/2.3, with a half field of 44.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.3 (focal length divided by entrance pupil diameter).
- Half field: 44.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.746 | 0.318 | 1.535 / 56.3 | element 1, asphere |
| 2 | -1.070 | 0.02 | air | asphere |
| 3 | infinity | 0.247 | air | stop |
| 4 | -0.394 | 0.2 | 1.607 / 26.6 | element 2, asphere |
| 5 | -0.380 | 0.154 | air | asphere |
| 6 | 0.542 | 0.17 | 1.640 / 23.3 | element 3, asphere |
| 7 | 0.451 | 0.25 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -55.472 | -4.8228E-01 | -5.237E+00 | 1.4252E+01 | 0 | 0 | 0 |
| 2 | -22.584 | -2.588E+00 | 9.9413E+00 | -2.8688E+00 | 0 | 0 | 0 |
| 4 | -1.933 | -1.378E+00 | -1.2585E+01 | -4.6697E+02 | 1.6829E+04 | -9.456E+04 | 0 |
| 5 | -12.134 | -1.5378E+01 | 1.8895E+02 | -1.7808E+03 | 1.0315E+04 | -2.299E+04 | 0 |
| 6 | -0.90117 | -4.6457E+00 | 1.6834E+01 | -5.1818E+01 | 9.0692E+01 | -5.8273E+01 | -1.4871E+01 |
| 7 | -4.832 | -1.3271E+00 | 2.8468E+00 | -5.8304E+00 | 4.0911E+00 | 5.2831E+00 | -7.3697E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16 | mm | 0.00583 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
