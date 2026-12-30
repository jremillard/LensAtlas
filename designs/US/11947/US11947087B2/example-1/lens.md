# Miniature camera lens, 5 elements, 3.63 mm, f/1.8

- lens: US11947087B2/example-1
- source: US11947087B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 1.8
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
five lenses of +-0+- refractive powers". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.63 mm at f/1.8, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3598 | air | stop |
| 2 | 1.3819 | 0.621 | 1.544 / 55.86 | element 1, asphere |
| 3 | 3.1957 | 0.0403 | air | asphere |
| 4 | 2.8925 | 0.21 | 1.671 / 19.48 | element 2, asphere |
| 5 | 2.4609 | 0.3636 | air | asphere |
| 6 | infinity | 0.3834 | 1.535 / 55.66 | element 3, asphere |
| 7 | infinity | 0.3582 | air | asphere |
| 8 | -5.0815 | 0.5524 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.2094 | 0.215 | air | asphere |
| 10 | 14.3437 | 0.4553 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.1430 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.4996 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.109485 | 1.96309E-02 | -1.965316E-01 | 8.445733E-01 | -1.958527E+00 | 2.045365E+00 | 2.469822E-01 | -2.81817E+00 | 2.554451E+00 | -7.714514E-01 |
| 3 | 0.5159893 | -3.478435E-01 | -1.585724E+00 | 1.495298E+01 | -5.598312E+01 | 1.243143E+02 | -1.740764E+02 | 1.50463E+02 | -7.324215E+01 | 1.533838E+01 |
| 4 | 0.433687 | -3.932523E-01 | -2.014276E+00 | 1.97235E+01 | -7.580828E+01 | 1.738658E+02 | -2.526192E+02 | 2.276889E+02 | -1.15988E+02 | 2.547475E+01 |
| 5 | -0.7250467 | 1.597878E-01 | -4.941724E+00 | 4.367168E+01 | -2.110428E+02 | 6.382435E+02 | -1.227197E+03 | 1.45625E+03 | -9.716176E+02 | 2.789419E+02 |
| 6 | -1 | 1.712448E-02 | -2.796328E+00 | 1.981596E+01 | -8.596558E+01 | 2.345025E+02 | -4.047148E+02 | 4.287236E+02 | -2.548004E+02 | 6.547661E+01 |
| 7 | -1 | -1.395394E-01 | 1.574205E-01 | -1.78154E+00 | 6.682577E+00 | -1.425418E+01 | 1.842587E+01 | -1.43434E+01 | 6.219672E+00 | -1.142116E+00 |
| 8 | 0 | 7.600523E-02 | -3.141305E-01 | 4.714353E-01 | -8.855708E-01 | 1.521222E+00 | -1.851934E+00 | 1.376567E+00 | -5.480955E-01 | 8.92E-02 |
| 9 | -2.466285 | 7.12629E-02 | -2.638511E-01 | 3.940781E-01 | -3.913931E-01 | 2.656622E-01 | -9.0188E-02 | 1.554599E-03 | 6.79358E-03 | -1.21142E-03 |
| 10 | 21.71846 | -3.359768E-01 | 1.605923E-01 | 1.777543E-02 | -5.011791E-02 | 2.644113E-02 | -7.85643E-03 | 1.4099E-03 | -1.40978E-04 | 5.99244E-06 |
| 11 | -5.799982 | -2.172774E-01 | 1.843677E-01 | -1.200356E-01 | 5.542673E-02 | -1.752291E-02 | 3.61759E-03 | -4.569088E-04 | 3.138665E-05 | -8.704106E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
- Field: the patent also prints the image height 2.93 mm.
