# Miniature camera lens, 5 elements, 3.218 mm

- lens: US11892598B2/embodiment-1
- source: US11892598B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.218
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CHANGZHOU RAYTECH OPTRONICS CO., LTD. from the patent "Camera optical
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.218 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.49 | 0.455 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 5.172 | 0.267 | air | asphere |
| 3 | -9.789 | 0.429 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -2.298 | 0.178 | air | asphere |
| 5 | -1.243 | 0.469 | 1.67 / 19.39 | element 3, asphere |
| 6 | -2.371 | 0.269 | air | asphere |
| 7 | 10.839 | 0.609 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -1.258 | 0.136 | air | asphere |
| 9 | 7.117 | 0.426 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 0.806 | 0.498 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.8418 | 4.1006E-01 | -3.3243E+00 | 3.9466E+01 | -2.9812E+02 | 1.3958E+03 | -4.0771E+03 | 7.2279E+03 |
| 2 | 20.132 | 7.5397E-02 | -2.8895E+00 | 3.3763E+01 | -2.4619E+02 | 1.1193E+03 | -3.209E+03 | 5.6257E+03 |
| 3 | 33.79 | -1.5917E-01 | 6.3928E-01 | -8.0837E+00 | 5.7706E+01 | -2.7547E+02 | 8.2693E+02 | -1.4997E+03 |
| 4 | -2.949 | -1.7914E-01 | 5.4835E-01 | -5.8453E+00 | 3.522E+01 | -1.3532E+02 | 3.2615E+02 | -4.7316E+02 |
| 5 | -3.1467 | -2.8672E-01 | 7.4214E-01 | -7.3685E+00 | 4.2417E+01 | -1.4441E+02 | 3.0704E+02 | -3.9876E+02 |
| 6 | -3.6045 | 3.9367E-03 | -5.2803E-01 | 1.4196E+00 | -2.4232E+00 | 2.9758E+00 | -2.3243E+00 | 1.0105E+00 |
| 7 | 22.424 | 2.6919E-01 | -4.562E-01 | 4.5445E-01 | -3.2819E-01 | 1.1191E-01 | 1.7183E-02 | -2.837E-02 |
| 8 | -7.0277 | 3.9027E-01 | -2.7295E-01 | 8.7663E-02 | -3.0701E-02 | 2.0946E-02 | -1.0508E-02 | 2.8498E-03 |
| 9 | 2.1938 | -8.0399E-02 | -7.4089E-02 | 1.2141E-01 | -7.2904E-02 | 2.4175E-02 | -4.7858E-03 | 5.6392E-04 |
| 10 | -5.057 | -1.2927E-01 | 8.0314E-02 | -4.2474E-02 | 1.5731E-02 | -3.8246E-03 | 5.9948E-04 | -5.903E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.1115E+03 | 2.977E+03 |
| 2 | -5.5095E+03 | 2.311E+03 |
| 3 | 1.4887E+03 | -6.1438E+02 |
| 4 | 3.7372E+02 | -1.2194E+02 |
| 5 | 2.8715E+02 | -8.7208E+01 |
| 6 | -1.8792E-01 | 2.1046E-03 |
| 7 | 8.8577E-03 | -9.3162E-04 |
| 8 | -3.9131E-04 | 2.1559E-05 |
| 9 | -3.6563E-05 | 1.0055E-06 |
| 10 | 3.3606E-06 | -8.4893E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.218 | mm | 0.0129 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
