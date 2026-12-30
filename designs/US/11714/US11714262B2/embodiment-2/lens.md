# Camera lens, 5 elements, 3.304 mm, f/2.48

- lens: US11714262B2/embodiment-2
- source: US11714262B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.304
- f_number: 2.48
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.304 mm at f/2.48, with a half field of 41
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.058 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.947 | 1.227 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -7.696 | 0.05 | air | asphere |
| 3 | -11.629 | 0.22 | 1.67 / 19.39 | element 2, asphere |
| 4 | 13.942 | 0.205 | air | asphere |
| 5 | -128.493 | 0.24 | 1.64 / 23.54 | element 3, asphere |
| 6 | 5.576 | 0.275 | air | asphere |
| 7 | 2.855 | 0.636 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.852 | 0.136 | air | asphere |
| 9 | 1.117 | 0.333 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 0.558 | 0.283 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.465 | 2.075E-01 | 3.0076E-01 | -8.0666E+00 | 6.286E+01 | -2.8847E+02 | 8.2473E+02 | -1.4396E+03 |
| 2 | 77.588 | 2.8187E-01 | -4.2428E+00 | 1.8379E+01 | -4.8956E+01 | 9.3188E+01 | -1.2602E+02 | 1.1485E+02 |
| 3 | 170.66 | 5.5486E-01 | -5.014E+00 | 1.674E+01 | -3.0114E+01 | 2.8534E+01 | -9.7304E-01 | -3.0909E+01 |
| 4 | 99 | 4.77E-01 | -1.8596E+00 | 2.0866E+00 | 4.565E+00 | -2.7343E+01 | 5.3926E+01 | -5.6915E+01 |
| 5 | 250 | -1.0645E-01 | 3.1797E-01 | -1.1896E+00 | 3.2782E+00 | -7.0038E+00 | 1.1256E+01 | -1.2836E+01 |
| 6 | -19.469 | -4.3126E-01 | 8.0034E-01 | -2.2302E+00 | 5.7693E+00 | -1.0921E+01 | 1.3765E+01 | -1.0883E+01 |
| 7 | -11.261 | 1.3236E-01 | -6.874E-01 | 1.5876E+00 | -2.3267E+00 | 2.0228E+00 | -9.3553E-01 | 1.2039E-01 |
| 8 | 0.32462 | 1.2892E-01 | -5.7513E-02 | 1.0135E-02 | 7.5545E-02 | -1.1481E-01 | 7.0512E-02 | -2.1883E-02 |
| 9 | -12.059 | -7.4147E-01 | 7.7493E-01 | -5.3172E-01 | 2.8768E-01 | -1.1716E-01 | 3.2756E-02 | -5.7966E-03 |
| 10 | -4.2331 | -3.6897E-01 | 4.1509E-01 | -3.2716E-01 | 1.8178E-01 | -7.0325E-02 | 1.8142E-02 | -2.9275E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.4041E+03 | -5.8676E+02 |
| 2 | -6.4631E+01 | 1.7585E+01 |
| 3 | 3.1643E+01 | -1.0432E+01 |
| 4 | 3.1914E+01 | -7.519E+00 |
| 5 | 8.6654E+00 | -2.4672E+00 |
| 6 | 4.7859E+00 | -8.5883E-01 |
| 7 | 5.8276E-02 | -1.6427E-02 |
| 8 | 3.42E-03 | -2.1509E-04 |
| 9 | 5.8115E-04 | -2.5129E-05 |
| 10 | 2.69452E-04 | -1.0149E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.304 | mm | 0.0132 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K of surface 1 is printed twice, 15.465 and -0.15465. The sign of the second and the power of ten
  of the first are taken: -15.465. The lens is still not sharp: at half the field the spot is over
  0.1 mm. A_8 of surface 4, printed 2.0866, would have to be about 2.7; another misprint there is
  likely. All other numbers are as printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
