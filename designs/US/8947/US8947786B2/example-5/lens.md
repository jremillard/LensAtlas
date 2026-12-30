# Zoom lens, 10 elements, 2.9 to 10 mm, f/1.46 to 2.90

- lens: US8947786B2/example-5
- source: US8947786B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.9 to 10
- f_number: 1.46 to 2.90
- half_field_deg: 63.47 to 18.685
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 4 aspheric surfaces. The focal length is 2.9 to 10 mm at
f/1.46 to 2.90, with a half field of 63.47 to 18.685 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d11 | d19 |
|---|---|---|---|---|---|---|
| 1 | 2.9 | 1.46 | 63.47 | 14.17 | 10.22 | 5 |
| 2 | 6.45 | 1.94 | 28.775 | 0.84 | 5.59 | 9.63 |
| 3 | 10 | 2.90 | 18.685 | 0.27 | 0.96 | 14.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.7277 | 4 | 1.7859 / 44.2 | element 1 |
| 2 | 12.1543 | 2.53 | air |  |
| 3 | 15.9081 | 1.83 | 1.90366 / 31.3 | element 2 |
| 4 | 8.8315 | 5.45 | air |  |
| 5 | -41.4438 | 0.9 | 1.81568 / 46.4 | element 3 |
| 6 | 12.3259 | 1.26 | air |  |
| 7 | 24.479 | 3.05 | 1.84666 / 23.8 | element 4 |
| 8 | -22.2264 | 0.44 | air |  |
| 9 | -20.0675 | 1.04 | 1.79594 / 39.9 | element 5, asphere |
| 10 | -58.686 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 9.2899 | 2.38 | 1.497 / 81.5 | element 6, asphere |
| 13 | 400.2794 | 0.1 | air | asphere |
| 14 | 23.4713 | 0.97 | 1.74513 / 53.5 | element 7 |
| 15 | 9.0032 | 4.5 | 1.497 / 81.5 | element 8 |
| 16 | -10.1392 | 1.01 | air |  |
| 17 | 22.5958 | 2.26 | 1.78748 / 33.8 | element 9 |
| 18 | 5.5265 | 2.96 | 1.497 / 81.5 | element 10 |
| 19 | -74.5264 | d19 | air |  |
| 20 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.93 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | 0.97935 | -2.61195E-04 | -2.78349E-05 | 2.77179E-06 | 4.55382E-07 | -1.46739E-07 | 1.79701E-08 | -2.58669E-09 |
| 10 | 58.4702 | -2.60637E-04 | -5.72452E-05 | -9.94304E-07 | 3.80916E-07 | -2.67749E-08 | 1.25689E-08 | 2.43783E-10 |
| 12 | 1.60936 | 9.7749E-05 | -4.24224E-04 | 4.08898E-05 | -7.73186E-06 | -3.86456E-06 | 1.97928E-07 | 3.11689E-07 |
| 13 | -371837 | 3.15654E-04 | 8.29776E-04 | -3.37792E-04 | 1.05298E-04 | -8.93777E-06 | -1.61128E-06 | -6.52667E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | -1.32127E-10 | -1.09629E-11 | 7.62891E-13 | 4.49552E-14 | -4.67291E-14 | 6.07865E-15 | 1.56716E-15 |
| 10 | -2.33117E-10 | -2.30893E-11 | -3.25038E-12 | -9.18148E-13 | -5.77743E-14 | 1.32855E-15 | -1.29741E-15 |
| 12 | -5.86781E-08 | -7.32892E-09 | -6.15629E-10 | 7.00323E-10 | 2.94619E-11 | -1.0675E-11 | -3.82655E-12 |
| 13 | 8.10244E-08 | 1.09439E-08 | -3.35176E-09 | 1.56652E-10 | -1.28614E-10 | 6.74671E-12 | 3.46305E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | -7.63225E-16 | 2.29441E-17 | -1.87899E-19 | -6.3067E-19 |
| 10 | 1.50066E-16 | 7.38087E-17 | 2.70688E-17 | -4.20799E-18 |
| 12 | -2.82871E-13 | 6.75747E-14 | 4.54579E-14 | -6.15656E-15 |
| 13 | 2.62452E-13 | -3.35941E-14 | -2.22295E-14 | 2.32962E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.9 | mm | 0.0116 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 6.45 | mm | 0.0258 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
