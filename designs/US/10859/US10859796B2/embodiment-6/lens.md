# Miniature camera lens, 6 elements, 3.87 mm, f/1.69

- lens: US10859796B2/embodiment-6
- source: US10859796B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 1.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.87 mm at f/1.69.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4067 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.05.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6785 | 0.71 | 1.62 / 64.1 | element 1, asphere |
| 2 | 5.2021 | 0.0967 | air | asphere |
| 3 | 3.8462 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.4759 | 0.4024 | air | asphere |
| 5 | 96.5645 | 0.5682 | 1.55 / 56.1 | element 3, asphere |
| 6 | 34.1251 | 0.3825 | air | asphere |
| 7 | 34.1771 | 0.4972 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.9214 | 0.0312 | air | asphere |
| 9 | -26.4056 | 0.35 | 1.65 / 23.5 | element 5, asphere |
| 10 | -13.7458 | 0.0914 | air | asphere |
| 11 | 7.219 | 0.33 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.2358 | 0.5033 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5787 | 6.1804E-02 | 3.4033E-03 | -3.4696E-02 | 5.895E-02 | -6.009E-02 | 3.0669E-02 | -7.2163E-03 |
| 2 | -37.6742 | -1.0144E-01 | 1.0806E-01 | 1.4464E-02 | -2.029E-01 | 2.4999E-01 | -1.4087E-01 | 3.0573E-02 |
| 3 | -25.1493 | -1.6119E-01 | 2.5986E-01 | 2.7605E-02 | -3.7524E-01 | 4.3038E-01 | -2.0243E-01 | 3.2002E-02 |
| 4 | -16.8512 | 3.1557E-02 | 5.7324E-02 | 2.753E-01 | -6.2792E-01 | 7.1338E-01 | -4.1032E-01 | 1.3174E-01 |
| 5 | -80 | -1.1395E-01 | -1.6726E-01 | 8.015E-01 | -2.1428E+00 | 3.2208E+00 | -2.5841E+00 | 8.8092E-01 |
| 6 | 79.1813 | -9.8597E-02 | -6.1531E-02 | 1.1663E-01 | -2.056E-01 | 2.1471E-01 | -1.1364E-01 | 2.5674E-02 |
| 7 | -80 | 2.3282E-02 | 1.6671E-02 | -4.8096E-02 | 6.113E-03 | 1.2506E-02 | -8.0734E-03 | 1.6092E-03 |
| 8 | -13.8203 | -5.7454E-02 | 1.1753E-01 | -1.2888E-01 | 8.9872E-02 | -3.7302E-02 | 7.9728E-03 | -6.7447E-04 |
| 9 | -44.6756 | 1.2721E-01 | -2.851E-01 | 1.4365E-01 | -1.4727E-02 | -9.6776E-03 | 3.3687E-03 | -3.2997E-04 |
| 10 | -25.7191 | 2.4459E-01 | -4.6426E-01 | 3.2676E-01 | -1.2764E-01 | 2.9345E-02 | -3.6789E-03 | 1.9267E-04 |
| 11 | -23.7817 | -2.1334E-01 | 1.8068E-02 | 6.4621E-02 | -3.4958E-02 | 8.1245E-03 | -9.1807E-04 | 4.1233E-05 |
| 12 | -6.408 | -2.0793E-01 | 1.417E-01 | -5.8523E-02 | 1.4868E-02 | -2.3286E-03 | 2.0683E-04 | -7.9281E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.88569). The
  patent means something else, or the number was misread.
- Misprint corrected: A8 of surface 2 is 1.4464E-02 here, the patent prints 0.14464. As printed,
  real rays do not come together; with the corrected value they do over most of the field, and the
  other embodiments have the same sign and size there.
