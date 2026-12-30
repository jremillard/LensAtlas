# Miniature camera lens, 5 elements, 2.68 mm, f/2

- lens: US11754813B2/example-2
- source: US11754813B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 2.68 mm at f/2, with a half field of 42.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 42.7 degrees.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.7426 | 0.6712 | 1.545 / 55.98 | element 1, asphere |
| 3 | 35.3824 | 0.2466 | air | asphere |
| 4 | -7.2012 | 0.3836 | 1.671 / 19.48 | element 2, asphere |
| 5 | -91.2745 | 0.1967 | air | asphere |
| 6 | -2.4067 | 0.5068 | 1.545 / 55.98 | element 3, asphere |
| 7 | -0.9065 | 0.04 | air | asphere |
| 8 | -51.3889 | 0.3113 | 1.671 / 19.48 | element 4, asphere |
| 9 | 7.2981 | 0.1506 | air | asphere |
| 10 | 1.0273 | 0.33 | 1.545 / 55.98 | element 5, asphere |
| 11 | 0.6285 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.563 / 51.30 | filter or cover glass |
| 13 | infinity | 0.412708 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.166508E-02 | 6.175063E-02 | -5.484121E-01 | 1.218451E+00 | -1.211958E+00 | 1.501062E-03 | 0 | 0 | 0 |
| 3 | 0 | -1.858009E-01 | -7.483854E-02 | -1.927776E-01 | -1.363446E-01 | 5.828685E-01 | -4.717217E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.877875E-01 | 2.171191E-01 | -1.743992E+00 | 2.751087E+00 | -1.09987E+00 | -1.661424E-01 | 0 | 0 | 0 |
| 5 | 0 | -2.738824E-01 | 6.335431E-01 | -1.346926E+00 | 1.426215E+00 | -7.857791E-01 | 1.835678E-01 | 0 | 0 | 0 |
| 6 | 0 | -3.225875E-01 | 1.331739E+00 | -1.189293E+00 | -9.369386E-01 | 2.794655E+00 | -2.247615E+00 | 6.375E-01 | 0 | 0 |
| 7 | -4.039101 | -6.226708E-01 | 1.709956E+00 | -2.912531E+00 | 3.246003E+00 | -1.951271E+00 | 4.69924E-01 | 4.839694E-03 | 0 | 0 |
| 8 | -1 | 2.638937E-01 | -1.228668E-01 | -5.562261E-01 | 9.752468E-01 | -7.60877E-01 | 2.893807E-01 | -4.291428E-02 | 0 | 0 |
| 9 | 15.47492 | 3.436333E-01 | -6.68056E-01 | 6.10877E-01 | -3.539887E-01 | 1.222869E-01 | -2.212438E-02 | 1.558688E-03 | 0 | 0 |
| 10 | -9.377219 | -9.400596E-02 | -2.397102E-01 | 2.851345E-01 | -1.383891E-01 | 3.643128E-02 | -5.217288E-03 | 3.259606E-04 | 3.190262E-06 | -1.026926E-06 |
| 11 | -3.95419 | -1.833529E-01 | 4.631007E-02 | 3.555782E-02 | -5.258188E-02 | 3.160545E-02 | -1.041548E-02 | 1.914639E-03 | -1.822258E-04 | 6.906664E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0118 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.4231 for the last distance. There the rays do not meet: they come together
  0.4127 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rays in the inner 75 percent of the aperture meet within 3.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 2.52 mm.
