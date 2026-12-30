# Camera lens, 11 elements, 46.29 mm, f/2.89

- lens: US10591702B2/example-3
- source: US10591702B2
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.29
- f_number: 2.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 46.29 mm at f/2.89.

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
| 1 | 423.39447 | 1.7 | 1.56732 / 42.82 | element 1 |
| 2 | 24.46063 | 5.72 | air |  |
| 3 | 101.7505 | 1.5 | 1.497 / 81.61 | element 2 |
| 4 | 33.86324 | 1.93 | air |  |
| 5 | 36.10614 | 4.26 | 1.83481 / 42.72 | element 3 |
| 6 | 99.34008 | 6.97 | air |  |
| 7 | 26.32312 | 8 | 1.6516 / 58.55 | element 4 |
| 8 | -105.36687 | 2.84 | air |  |
| 9 | -93.85093 | 8.15 | 1.497 / 81.61 | element 5 |
| 10 | -15.765 | 1.01 | 1.51742 / 52.43 | element 6 |
| 11 | -120.39419 | 4.59 | air |  |
| 12 | infinity | 9.1 | air | stop |
| 13 | -14.26229 | 1.1 | 1.69895 / 30.05 | element 7 |
| 14 | 282.14 | 6.13 | 1.497 / 81.61 | element 8 |
| 15 | -23.27116 | 0.15 | air |  |
| 16 | 120.59544 | 8.7 | 1.854 / 40.38 | element 9, asphere |
| 17 | -30.25035 | 2.3 | air | asphere |
| 18 | -42.34552 | 3.27 | 1.85478 / 24.8 | element 10 |
| 19 | -32.27 | 1.51 | 1.62588 / 35.7 | element 11 |
| 20 | -438.25596 | 25 | air |  |
| 21 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 22 | infinity | 4.078 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 16 | -1 | 2.4524044E-06 | -9.9118837E-07 | 7.4450054E-08 | 1.0574635E-09 | -3.2438613E-10 | 8.3777086E-12 | 2.7473344E-13 |
| 17 | -1 | 1.0113984E-05 | -1.3512634E-06 | 1.5965913E-07 | -6.1463324E-09 | -4.2772151E-10 | 5.3409441E-11 | -1.03875E-12 |

| surface | A11 | A12 |
|---|---|---|
| 16 | -1.3957315E-14 | 3.1206469E-16 |
| 17 | -7.7119498E-14 | 3.0352213E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.29 | mm | 0.185 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
