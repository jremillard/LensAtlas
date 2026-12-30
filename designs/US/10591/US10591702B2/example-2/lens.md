# Camera lens, 11 elements, 46.321 mm, f/2.88

- lens: US10591702B2/example-2
- source: US10591702B2
- example: Example 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.321
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 46.321 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 431.05813 | 1.7 | 1.56732 / 42.82 | element 1 |
| 2 | 24.69861 | 4.91 | air |  |
| 3 | 64.33407 | 1.5 | 1.48749 / 70.44 | element 2 |
| 4 | 29.22841 | 2.82 | air |  |
| 5 | 32.08779 | 4.41 | 1.83481 / 42.72 | element 3 |
| 6 | 73.66471 | 7.66 | air |  |
| 7 | 27.22487 | 6.73 | 1.6516 / 58.55 | element 4 |
| 8 | -105.36487 | 2.98 | air |  |
| 9 | -110.28451 | 8.1 | 1.497 / 81.61 | element 5 |
| 10 | -15.506 | 1.01 | 1.51742 / 52.43 | element 6 |
| 11 | -153.291 | 4.61 | air |  |
| 12 | infinity | 9.33 | air | stop |
| 13 | -14.55619 | 1.1 | 1.69895 / 30.05 | element 7 |
| 14 | 196.08 | 5.68 | 1.497 / 81.61 | element 8 |
| 15 | -26.0961 | 0.15 | air |  |
| 16 | 146.07815 | 8.32 | 1.854 / 40.38 | element 9, asphere |
| 17 | -30.01494 | 2.73 | air | asphere |
| 18 | -49.00536 | 3.02 | 1.85026 / 32.27 | element 10 |
| 19 | -35.931 | 1.51 | 1.58144 / 40.75 | element 11 |
| 20 | -431.11403 | 25 | air |  |
| 21 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 22 | infinity | 3.722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 16 | -1 | 1.8484096E-06 | -9.1303858E-07 | 7.124057E-08 | 9.3424353E-10 | -3.140536E-10 | 8.6032797E-12 | 2.6953224E-13 |
| 17 | -1 | 1.0362419E-05 | -1.4579874E-06 | 1.8529048E-07 | -8.3025727E-09 | -4.080038E-10 | 6.0908486E-11 | -1.3517154E-12 |

| surface | A11 | A12 |
|---|---|---|
| 16 | -1.4114966E-14 | 3.3215425E-16 |
| 17 | -8.2786576E-14 | 3.4650194E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.321 | mm | 0.185 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
