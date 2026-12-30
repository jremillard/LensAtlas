# Camera lens, 8 elements, 3.94 mm, f/1.8

- lens: US11493733B2/example-10
- source: US11493733B2
- example: Example 10, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 1.8
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements and 16 aspheric surfaces. The focal length is 3.98 mm at f/1.8, with a half field
of 35.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0776 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8571 | 0.6894 | 1.55 / 56.1 | element 1, asphere |
| 2 | 12.1686 | 0.1176 | air | asphere |
| 3 | 11.0595 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.9328 | 0.0473 | air | asphere |
| 5 | 3.4032 | 0.23 | 1.67 / 20.4 | element 3, asphere |
| 6 | 3.3358 | 0.2117 | air | asphere |
| 7 | 8.8654 | 0.4489 | 1.55 / 56.1 | element 4, asphere |
| 8 | -9.2581 | 0.1321 | air | asphere |
| 9 | 32.791 | 0.2302 | 1.67 / 20.4 | element 5, asphere |
| 10 | 13.3388 | 0.1659 | air | asphere |
| 11 | -368.672 | 0.2999 | 1.67 / 20.4 | element 6, asphere |
| 12 | 3525.728 | 0.1434 | air | asphere |
| 13 | -18634 | 0.446 | 1.55 / 56.1 | element 7, asphere |
| 14 | -1.7949 | 0.3663 | air | asphere |
| 15 | -3.32 | 0.2748 | 1.54 / 55.7 | element 8, asphere |
| 16 | 1.6106 | 0.2317 | air | asphere |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.4845 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1185 | -8.77E-03 | -5.3E-03 | -2.91E-03 | -2.59E-03 | 2.065E-03 | -1.98E-03 | 2.83E-04 | 1.7E-04 | -4.3E-05 |
| 2 | -2.4237 | -6.019E-02 | -4.52E-03 | 1.0781E-01 | -1.9085E-01 | 1.7822E-01 | -1.0166E-01 | 3.4567E-02 | -6.27E-03 | 4.42E-04 |
| 3 | 16.8044 | -6.187E-02 | -6.203E-02 | 4.4817E-01 | -9.933E-01 | 1.5044E+00 | -1.6761E+00 | 1.2929E+00 | -5.945E-01 | 1.2046E-01 |
| 4 | -7.7589 | 3.9154E-02 | -3.4774E-01 | 9.2213E-01 | -1.9643E+00 | 3.4769E+00 | -4.7198E+00 | 4.521E+00 | -2.5801E+00 | 6.5825E-01 |
| 5 | -14.5382 | 7.0249E-02 | -2.7095E-01 | 3.2605E-01 | -2.7031E-01 | -2.0632E-01 | 1.2333E+00 | -1.7259E+00 | 1.1772E+00 | -3.395E-01 |
| 6 | -2.9412 | -2.449E-02 | 3.8308E-02 | -3.2285E-01 | 1.4964E+00 | -4.9643E+00 | 1.0449E+01 | -1.2974E+01 | 8.806E+00 | -2.5179E+00 |
| 7 | 63.9173 | -1.0366E-01 | 1.2711E-01 | -1.1225E+00 | 4.8751E+00 | -1.3559E+01 | 2.3684E+01 | -2.5329E+01 | 1.5235E+01 | -3.9248E+00 |
| 8 | 70.7382 | -1.7012E-01 | 5.2909E-02 | -5.1906E-01 | 1.5278E+00 | -2.5063E+00 | 2.5767E+00 | -1.6599E+00 | 6.3692E-01 | -1.1493E-01 |
| 9 | -99 | -2.255E-01 | 2.4473E-01 | -1.1699E+00 | 2.3289E+00 | -1.8578E+00 | -8.1885E-01 | 2.8802E+00 | -2.1761E+00 | 5.6614E-01 |
| 10 | 11.9305 | -2.1791E-01 | 5.124E-01 | -1.5638E+00 | 2.8925E+00 | -3.156E+00 | 1.8131E+00 | -3.5358E-01 | -1.1779E-01 | 5.078E-02 |
| 11 | -99 | -2.4916E-01 | 5.1136E-01 | -9.0429E-01 | 9.7534E-01 | -4.1707E-01 | -2.611E-01 | 3.5607E-01 | -1.3051E-01 | 1.5088E-02 |
| 12 | -99 | -1.966E-01 | 2.2029E-01 | -2.8091E-01 | 1.8195E-01 | 8.308E-02 | -2.447E-01 | 1.7675E-01 | -5.622E-02 | 6.779E-03 |
| 13 | 99 | -3.5E-03 | -7.262E-02 | -1.036E-02 | 9.7655E-02 | -8.72E-02 | 1.101E-02 | 1.9952E-02 | -1.068E-02 | 1.749E-03 |
| 14 | -12.3815 | -4.162E-02 | 1.1921E-01 | -3.0604E-01 | 4.3746E-01 | -3.5695E-01 | 1.7208E-01 | -4.867E-02 | 7.485E-03 | -4.8E-04 |
| 15 | -1.1266 | -2.3748E-01 | 1.5875E-01 | -8.762E-02 | 5.755E-02 | -2.484E-02 | 5.76E-03 | -6.2E-04 | 1.18E-05 | 1.9E-06 |
| 16 | -11.3881 | -1.5542E-01 | 1.231E-01 | -7.227E-02 | 3.0362E-02 | -8.97E-03 | 1.793E-03 | -2.3E-04 | 1.7E-05 | -5.5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0603 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.2 %
  short (3.932 instead of 3.98 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 3.984 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
