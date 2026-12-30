# Miniature camera lens, 3 elements, 1.261 mm, f/2

- lens: US9733452B2/example-1
- source: US9733452B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.261
- f_number: 2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a
wide field of view". It has 3 elements and 6 aspheric surfaces. The focal length is 1.261 mm at f/2,
with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 2.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | -0.015 | air | stop |
| 3 | 1.064 | 0.472 | 1.544 / 56.000 | element 1, asphere |
| 4 | -0.717 | 0.162 | air | asphere |
| 5 | -0.266 | 0.203 | 1.651 / 21.500 | element 2, asphere |
| 6 | -0.457 | 0.03 | air | asphere |
| 7 | 0.728 | 0.356 | 1.544 / 56.000 | element 3, asphere |
| 8 | 0.849 | 0.396 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.167 | filter or cover glass |
| 10 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 1.3254 | -1.2526E+00 | 1.3739E+01 | -4.9471E+02 | 7.5109E+03 | -6.3337E+04 | 2.1272E+05 |
| 4 | 0.8127 | -6.1063E-01 | -1.0199E+01 | 1.0909E+02 | 3.4441E+02 | -6.9899E+03 | 1.9473E+04 |
| 5 | -2.0708 | -1.0513E+00 | -1.8279E+01 | 7.2782E+02 | -4.6061E+03 | 3.2982E+03 | 3.2064E+04 |
| 6 | -3.8028 | -3.1873E+00 | 2.6712E+01 | -6.1788E+01 | 0 | -5.6296E+03 | 1.2124E+04 |
| 7 | -0.36352 | -4.9778E+00 | 1.9927E+01 | -5.3567E+01 | 0 | 1.0192E+03 | -2.013E+03 |
| 8 | -0.51363 | -2.2207E+00 | 4.7435E+00 | -9.6097E+00 | 0 | -6.8359E+00 | -5.4213E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.261 | mm | 0.00504 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.6 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
