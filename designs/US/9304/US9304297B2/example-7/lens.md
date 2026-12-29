# Miniature camera lens, 6 elements, 2.07 mm

- lens: US9304297B2/example-7
- source: US9304297B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 2.8
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 10 aspheric surfaces. The focal length is
2.07 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.66385 | 1.128 | 1.53385 / 53.84 | element 1 |
| 2 | -3.08243 | 0.07 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 2.17891 | 0.726 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -1.04317 | 0.076 | air | asphere |
| 6 | -2.25751 | 0.26 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 4.87968 | 0.505 | air | asphere |
| 8 | -0.80223 | 0.535 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -0.62528 | 0.07 | air | asphere |
| 10 | -1.75927 | 0.264 | 1.53385 / 53.84 | element 5, asphere |
| 11 | -2.19919 | 0.07 | air | asphere |
| 12 | 1.81595 | 0.336 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.2246 | 0.453 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -25.801121 | -5.2655915E-02 | 5.5149625E-01 | -1.2021846E+00 | 1.3382454E+00 | -2.8098986E-01 | -2.5839185E+00 | -1.4698232E+00 |
| 5 | -0.34268442 | 1.1305118E-01 | -1.3117187E-01 | 2.9035007E-01 | -6.4593661E-01 | -3.1451449E-01 | 3.6274208E-01 | -1.6447117E+00 |
| 6 | -7.1448107 | 1.5388007E-01 | -3.2751096E-01 | 1.9184419E-01 | -9.1626227E-01 | -4.108179E-01 | 1.3080511E+00 | -1.1972722E-01 |
| 7 | -4.2078674 | 8.0527562E-02 | -2.620364E-01 | 9.9932361E-01 | -2.8585344E+00 | 3.1024552E+00 | -1.0467583E+00 | -1.2452941E-01 |
| 8 | -0.78475364 | -3.3063118E-01 | 2.1279122E+00 | -7.2750075E+00 | 1.470955E+01 | -1.4958234E+01 | 5.5164253E+00 | 2.4803473E+00 |
| 9 | -1.26209629 | -2.8187366E-01 | 1.4370175E+00 | -4.1401092E+00 | 5.7283397E+00 | -3.4788534E+00 | -3.1310092E-01 | 1.4508491E+00 |
| 10 | -1.94677293 | 8.1760697E-02 | -8.2719312E-02 | -4.9390818E-02 | -1.9791584E-02 | 1.2128124E-03 | -6.843189E-03 | -9.4726124E-03 |
| 11 | 0.00000899999999993 | -4.9142001E-02 | 2.5366837E-02 | -4.8303228E-03 | -3.1513532E-03 | -3.3822903E-04 | 1.1293512E-03 | 2.821545E-03 |
| 12 | -0.4747353 | 7.8889632E-02 | -1.0070889E+00 | 1.1057872E+00 | -4.0120315E-01 | -1.4644685E-01 | 1.8625621E-01 | -6.160305E-02 |
| 13 | -8.7559478 | 1.3080503E-01 | -4.6104821E-01 | 2.8627929E-01 | 9.0022331E-02 | -2.162738E-01 | 1.1992016E-01 | -3.0647959E-02 |

| surface | A10 |
|---|---|
| 4 | 5.423609E+00 |
| 5 | 3.9906021E+00 |
| 6 | 1.6852203E+00 |
| 7 | 1.1307747E-01 |
| 8 | -2.1409074E+00 |
| 9 | -4.4102535E-01 |
| 10 | -1.0456443E-02 |
| 11 | 2.6264856E-03 |
| 12 | 6.8838408E-03 |
| 13 | 3.3531823E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.00828 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.81 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
