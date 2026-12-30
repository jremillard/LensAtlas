# Wide-angle lens, 5 elements, 1.872 mm, f/2.22

- lens: US11796768B2/embodiment-3
- source: US11796768B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.872
- f_number: 2.22
- half_field_deg: 59.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens including
five lenses of-+++-refractive powers". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.872 mm at f/2.22, with a half field of 59.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.628 | 0.529 | 1.5661 / 37.71 | element 1, asphere |
| 2 | 1.517 | 0.299 | air | asphere |
| 3 | 2.645 | 0.81 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -5.184 | 0.06 | air | asphere |
| 5 | 3.054 | 0.23 | 1.6153 / 25.94 | element 3, asphere |
| 6 | -67.851 | 0.06 | air | asphere |
| 7 | -6.203 | 1.077 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -0.784 | 0.03 | air | asphere |
| 9 | 2.204 | 0.495 | 1.67 / 19.39 | element 5, asphere |
| 10 | 0.684 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -46.344 | 2.3564E-01 | -8.7496E-03 | -3.7052E-01 | 9.3162E-01 | -1.0801E+00 | 6.3981E-01 | -1.5388E-01 |
| 2 | -16.361 | 9.8963E-01 | 6.4026E+00 | -9.6575E+01 | 7.3304E+02 | -2.9877E+03 | 6.3713E+03 | -5.4455E+03 |
| 3 | -11.122 | 1.5454E-01 | 2.5776E-01 | -1.2295E+00 | 2.02E+00 | 0 | 0 | 0 |
| 4 | 8.6441 | -1.464E+00 | 6.4427E+00 | -4.3736E+01 | 1.904E+02 | -5.0306E+02 | 8.1944E+02 | -7.6886E+02 |
| 5 | -15 | -1.2878E+00 | 4.8496E+00 | -2.2767E+01 | 7.7526E+00 | 3.141E+02 | -1.2508E+03 | 2.2888E+03 |
| 6 | -10 | -3.3012E-01 | 4.8256E+00 | -2.8001E+01 | 7.9265E+01 | -1.306E+02 | 1.3375E+02 | -8.4027E+01 |
| 7 | 8.0511 | 8.6382E-04 | 3.33E+00 | -1.6582E+01 | 4.1437E+01 | -6.371E+01 | 6.3357E+01 | -3.9945E+01 |
| 8 | -0.71893 | 3.3148E-01 | -1.4604E-02 | -1.3449E+00 | 3.9433E+00 | -5.3404E+00 | 3.8384E+00 | -1.4299E+00 |
| 9 | -36.795 | -2.347E-01 | 1.6167E-01 | -1.4488E+00 | 3.9823E+00 | -5.4041E+00 | 4.0001E+00 | -1.6364E+00 |
| 10 | -4.0204 | -2.594E-01 | 2.1508E-01 | -1.3868E-01 | 7.0052E-02 | -2.9375E-02 | 9.3811E-03 | -1.987E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 3.1991E+02 | 0 |
| 5 | -2.1384E+03 | 8.2218E+02 |
| 6 | 2.9288E+01 | -4.2233E+00 |
| 7 | 1.4552E+01 | -2.336E+00 |
| 8 | 2.3669E-01 | -9.0705E-03 |
| 9 | 3.4804E-01 | -3.0096E-02 |
| 10 | 2.3966E-04 | -1.2262E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.872 | mm | 0.00749 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
