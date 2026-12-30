# Miniature camera lens, 7 elements, 6.3 mm, f/1.71

- lens: US11867880B2/example-1
- source: US11867880B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 1.71
- half_field_deg: 43.92
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.3 mm at f/1.71, with a half field
of 43.92 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.8238 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3773 | 1 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.9879 | 0.0706 | air | asphere |
| 3 | 8.4322 | 0.3 | 1.68 / 19.2 | element 2, asphere |
| 4 | 6.1929 | 0.3698 | air | asphere |
| 5 | 14.481 | 0.3 | 1.68 / 19.2 | element 3, asphere |
| 6 | 16.4307 | 0.2001 | air | asphere |
| 7 | 25.0184 | 0.4295 | 1.55 / 56.1 | element 4, asphere |
| 8 | -79.9173 | 0.6 | air | asphere |
| 9 | 31.4558 | 0.51 | 1.57 / 37.3 | element 5, asphere |
| 10 | 34.7354 | 0.4405 | air | asphere |
| 11 | 6.2312 | 0.61 | 1.55 / 56.1 | element 6, asphere |
| 12 | -42.4187 | 0.9128 | air | asphere |
| 13 | -2.3722 | 0.55 | 1.54 / 55.7 | element 7, asphere |
| 14 | 17.5578 | 0.195 | air | asphere |
| 15 | infinity | 0.21 | 1.51 / 64.2 |  |
| 16 | infinity | 0.3817 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0399 | -3.022E-03 | 9.2235E-03 | -1.5861E-02 | 1.6849E-02 | -1.1336E-02 | 4.8219E-03 | -1.2566E-03 |
| 2 | -18.8854 | 1.9294E-05 | -3.4576E-03 | 5.5306E-03 | -1.1064E-02 | 1.2067E-02 | -7.4599E-03 | 2.6693E-03 |
| 3 | -18.5543 | -1.9503E-03 | -4.8855E-03 | 2.0768E-02 | -3.4014E-02 | 3.2583E-02 | -1.8605E-02 | 6.28E-03 |
| 4 | -0.6006 | 2.6101E-03 | 2.747E-02 | -7.4948E-02 | 1.3224E-01 | -1.4146E-01 | 9.3432E-02 | -3.7244E-02 |
| 5 | 69.7503 | -2.345E-02 | 4.2966E-02 | -1.254E-01 | 2.05E-01 | -2.0705E-01 | 1.2958E-01 | -4.8909E-02 |
| 6 | 98.9972 | -2.0464E-02 | -3.6617E-03 | 2.5038E-02 | -5.2539E-02 | 5.7373E-02 | -3.6232E-02 | 1.3364E-02 |
| 7 | 99 | -2.7628E-02 | 2.5506E-03 | -2.5543E-03 | -1.1467E-03 | 4.033E-03 | -3.4962E-03 | 1.5334E-03 |
| 8 | -99 | -2.3046E-02 | -2.5849E-03 | 9.2377E-03 | -2.0138E-02 | 2.1195E-02 | -1.2993E-02 | 4.7069E-03 |
| 9 | -15.8331 | -1.607E-02 | -2.0231E-02 | 4.203E-02 | -5.0519E-02 | 3.6087E-02 | -1.6073E-02 | 4.329E-03 |
| 10 | 40.6615 | -3.4359E-02 | 8.1982E-03 | -5.0607E-03 | 3.2013E-03 | -1.3997E-03 | 3.546E-04 | -4.9198E-05 |
| 11 | -6.057 | -9.9872E-03 | -9.3831E-03 | 1.5113E-03 | 1.4595E-04 | -9.9888E-05 | 2.0313E-05 | -2.144E-06 |
| 12 | -99 | 1.8807E-02 | -1.3402E-02 | 1.842E-03 | 2.018E-04 | -9.0305E-05 | 1.1709E-05 | -7.5907E-07 |
| 13 | -3.4418 | -1.1954E-02 | -7.0092E-03 | 3.9827E-03 | -7.9494E-04 | 8.7294E-05 | -5.8046E-06 | 2.3385E-07 |
| 14 | 11.0359 | -9.3676E-03 | 4.3961E-03 | 1.8465E-03 | -3.3119E-04 | 3.394E-05 | -2.133E-06 | 8.1703E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.8157E-04 | -1.1159E-05 |
| 2 | -5.0784E-04 | 3.9251E-05 |
| 3 | -1.1389E-03 | 8.4773E-05 |
| 4 | 8.2424E-03 | -7.7661E-04 |
| 5 | 1.023E-02 | -9.1406E-04 |
| 6 | -2.6184E-03 | 2.0574E-04 |
| 7 | -3.1522E-04 | 2.3759E-05 |
| 8 | -9.3637E-04 | 7.9469E-05 |
| 9 | -6.4445E-04 | 4.0605E-05 |
| 10 | 3.4896E-06 | -9.9466E-08 |
| 11 | 1.1528E-07 | -2.4916E-09 |
| 12 | 2.4588E-08 | -3.0839E-10 |
| 13 | -5.2718E-09 | 5.115E-11 |
| 14 | -1.7523E-09 | 1.6104E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.1 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 6.13 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. The calculated focal length is therefore 6.208 mm,
  not the printed 6.30 mm; with the usual third decimals of these plastics the difference gets
  smaller.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
