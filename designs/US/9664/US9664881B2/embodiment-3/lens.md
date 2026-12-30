# Miniature camera lens, 6 elements, 4.6 mm, f/2.2

- lens: US9664881B2/embodiment-3
- source: US9664881B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6
elements and 12 aspheric surfaces. The focal length is 4.6 mm at f/2.2, with a half field of 38.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.44 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.443 | 0.63 | 1.4971 / 81.6 | element 1, asphere |
| 2 | 5.469 | 0.15 | air | asphere |
| 3 | 3.55 | 0.22 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 2.77 | 0.56 | air | asphere |
| 5 | -9.091 | 0.42 | 1.54358 / 55.7 | element 3, asphere |
| 6 | -13.455 | 0.24 | air | asphere |
| 7 | 11.874 | 0.45 | 1.54358 / 55.7 | element 4, asphere |
| 8 | 75.764 | 0.35 | air | asphere |
| 9 | 45.952 | 0.47 | 1.63548 / 23.9 | element 5, asphere |
| 10 | 73.287 | 0.1 | air | asphere |
| 11 | 2.602 | 0.52 | 1.54358 / 55.7 | element 6, asphere |
| 12 | 1.426 | 0.44 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.64 | 2.45464E-02 | 1.6185E-02 | 1.36204E-02 | -2.70196E-02 | 1.91114E-02 | 0 |
| 2 | 0 | -1.92378E-02 | 5.17646E-02 | -8.52691E-02 | 8.05386E-02 | -2.29711E-02 | 0 |
| 3 | -1 | 1.3367E-04 | 5.68104E-02 | -9.99003E-02 | 1.332E-01 | -6.05658E-02 | 0 |
| 4 | 1.9 | 1.02231E-02 | 1.00893E-01 | -1.51655E-01 | 1.96161E-01 | -5.40377E-02 | 0 |
| 5 | -30 | -6.12335E-02 | 1.67148E-02 | -6.08669E-03 | 6.09407E-03 | 1.93812E-03 | 0 |
| 6 | -26 | -4.31565E-02 | -4.24956E-02 | 3.15261E-02 | 2.61258E-03 | -2.73656E-03 | 0 |
| 7 | 0 | 1.3359E-02 | -4.44689E-02 | -1.10441E-03 | 4.28662E-03 | -7.4129E-04 | 0 |
| 8 | 0 | -3.39336E-03 | -3.21559E-03 | -5.65026E-03 | 2.81949E-03 | -3.92578E-04 | 0 |
| 9 | -5.25 | -3.37622E-02 | -1.09649E-01 | 8.23252E-02 | -2.407E-02 | 3.30261E-03 | -1.81479E-04 |
| 10 | -32.5 | -7.75355E-02 | -2.32723E-02 | 2.03913E-02 | -4.37148E-03 | 3.84493E-04 | -1.21688E-05 |
| 11 | -70.82 | -1.38043E-01 | 4.2358E-02 | -5.70351E-03 | 3.90592E-04 | -1.31907E-05 | 1.72094E-07 |
| 12 | -11.43 | -4.10702E-02 | 8.78943E-03 | -1.2988E-03 | 6.46331E-05 | 3.26707E-06 | -2.94627E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
