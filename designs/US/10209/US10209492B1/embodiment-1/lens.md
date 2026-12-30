# Miniature camera lens, 6 elements, 4.128 mm, f/2

- lens: US10209492B1/embodiment-1
- source: US10209492B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.128
- f_number: 2
- half_field_deg: 40.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.128 mm at f/2, with a half field of 40.39
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.276 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.896 | 0.417 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.366 | 0.098 | air | asphere |
| 3 | 2.268 | 0.489 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.109 | 0.272 | air | asphere |
| 5 | -1071.594 | 0.219 | 1.705584 / 23.1 | element 3, asphere |
| 6 | -148.915 | 0.294 | air | asphere |
| 7 | -2.733 | 0.539 | 1.53 / 68.7 | element 4, asphere |
| 8 | -1.545 | 0.049 | air | asphere |
| 9 | -2.97 | 0.25 | 1.614 / 25.6 | element 5, asphere |
| 10 | -26.006 | 0.243 | air | asphere |
| 11 | 2.102 | 1.096 | 1.708107 / 42.32 | element 6, asphere |
| 12 | 1.876 | 0.648 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8658E-01 | -0.014447292 | 0.007145825 | -0.011990539 | 0.013469999 | -0.009490211 | 0.003123078 | -7.91E-04 |
| 2 | -6.0372E-01 | -0.053119444 | 0.008678773 | 0.008996368 | -0.004965237 | -0.016145121 | 0.007612232 | -0.000473788 |
| 3 | -5.6141E+00 | -0.006618662 | -0.03877324 | 0.009790082 | 0.036129819 | -0.074372826 | 0.032120206 | -0.003392346 |
| 4 | 1.1180E+01 | -0.05096643 | -0.039626489 | -0.041823658 | 0.055968899 | -0.069686301 | 0.027922376 | -6.85139E-05 |
| 5 | -4.8219E+13 | -0.079986531 | -0.036793335 | -0.06890408 | -0.010297061 | 0.028223107 | 0.004478198 | -0.001609119 |
| 6 | -1.0182E+08 | -0.039346568 | 0.035106904 | -0.13791871 | 0.15363703 | -0.087299231 | 0.020436979 | -0.000288536 |
| 7 | 2.8026E+00 | -0.02337796 | 0.056419161 | 0.075651813 | -0.056584536 | -0.011854447 | 2.06E-02 | -4.76E-03 |
| 8 | -2.9235E-01 | -0.00053109 | -0.033259579 | 0.062882006 | -0.036616969 | 0.018325722 | -2.81E-03 | -6.67E-05 |
| 9 | -1.5757E+01 | 0.053745183 | -0.21610571 | 0.35739058 | -0.42974817 | 3.03E-01 | -1.12E-01 | 1.65E-02 |
| 10 | 1.2063E+01 | -0.15836941 | 0.22916942 | -0.25792734 | 1.72E-01 | -6.36E-02 | 1.24E-02 | -9.94E-04 |
| 11 | -1.2447E+01 | -0.15836941 | 0.031721395 | -0.002320618 | -0.000273591 | 1.50452E-05 | 7.75E-06 | -7.40E-07 |
| 12 | -5.5223E+00 | -0.11032325 | 0.016205005 | -0.002997315 | 3.22E-04 | -1.76E-05 | 3.74E-07 | -2.14E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.128 | mm | 0.0165 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 40.39 deg | 3.512 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
