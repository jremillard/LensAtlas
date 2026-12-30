# Miniature camera lens, 5 elements, 3.63 mm, f/1.8

- lens: US11947087B2/example-2
- source: US11947087B2
- example: Example 2, TABLE-US-00002 in text.md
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
| 1 | infinity | -0.3535 | air | stop |
| 2 | 1.3731 | 0.6192 | 1.544 / 55.86 | element 1, asphere |
| 3 | 3.2879 | 0.04 | air | asphere |
| 4 | 3.0454 | 0.205 | 1.671 / 19.48 | element 2, asphere |
| 5 | 2.5197 | 0.3584 | air | asphere |
| 6 | infinity | 0.3929 | 1.535 / 55.66 | element 3, asphere |
| 7 | infinity | 0.3716 | air | asphere |
| 8 | -4.8278 | 0.5599 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.1764 | 0.2007 | air | asphere |
| 10 | 12.5693 | 0.4513 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.1042 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.4994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.08738263 | -1.484794E-02 | 2.343453E-01 | -1.91435E+00 | 8.370375E+00 | -2.172061E+01 | 3.423647E+01 | -3.22461E+01 | 1.666603E+01 | -3.649447E+00 |
| 3 | 0.5159893 | -3.940857E-01 | -1.201658E+00 | 1.374961E+01 | -5.497832E+01 | 1.283613E+02 | -1.876625E+02 | 1.683651E+02 | -8.46439E+01 | 1.823811E+01 |
| 4 | 0.9534546 | -4.853926E-01 | -1.068783E+00 | 1.484948E+01 | -5.981522E+01 | 1.388654E+02 | -2.01339E+02 | 1.791137E+02 | -8.90923E+01 | 1.889822E+01 |
| 5 | -1.066967 | 2.518315E-02 | -3.161572E+00 | 3.120328E+01 | -1.585349E+02 | 5.019304E+02 | -1.011367E+03 | 1.259282E+03 | -8.823785E+02 | 2.662613E+02 |
| 6 | -1 | -2.822121E-02 | -2.410789E+00 | 1.827395E+01 | -8.460972E+01 | 2.463512E+02 | -4.537118E+02 | 5.126048E+02 | -3.245385E+02 | 8.857284E+01 |
| 7 | -1 | -1.413775E-01 | 8.793969E-02 | -1.197918E+00 | 4.799631E+00 | -1.092398E+01 | 1.511163E+01 | -1.260304E+01 | 5.846298E+00 | -1.142116E+00 |
| 8 | 0 | 6.60546E-02 | -3.753137E-01 | 7.248172E-01 | -1.281163E+00 | 1.652152E+00 | -1.460787E+00 | 8.268979E-01 | -2.642727E-01 | 3.62E-02 |
| 9 | -2.314011 | 7.177787E-02 | -2.777709E-01 | 4.540283E-01 | -5.097521E-01 | 3.921725E-01 | -1.732363E-01 | 3.529659E-02 | -9.0493E-04 | -4.676916E-04 |
| 10 | 21.71846 | -3.499849E-01 | 2.124389E-01 | -3.932331E-02 | -1.873234E-02 | 1.590078E-02 | -5.457216E-03 | 1.030084E-03 | -1.029953E-04 | 4.236171E-06 |
| 11 | -5.799982 | -2.13555E-01 | 1.858305E-01 | -1.223597E-01 | 5.662121E-02 | -1.789417E-02 | 3.698436E-03 | -4.699846E-04 | 3.282584E-05 | -9.463898E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00002 or the text next to it |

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
