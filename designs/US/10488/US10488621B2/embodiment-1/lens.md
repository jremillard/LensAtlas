# Miniature camera lens, 7 elements, 4.078 mm, f/1.78

- lens: US10488621B2/embodiment-1
- source: US10488621B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.078
- f_number: 1.78
- half_field_deg: 39.975
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.078 mm at f/1.78, with a half field of
39.975 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.359 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.975 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.915 | 0.687 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 8.292 | 0.033 | air | asphere |
| 3 | 5.206 | 0.227 | 1.651 / 21.51 | element 2, asphere |
| 4 | 3.342 | 0.508 | air | asphere |
| 5 | -4.958 | 0.21 | 1.6422 / 22.41 | element 3, asphere |
| 6 | -9.07 | 0.033 | air | asphere |
| 7 | 7.132 | 0.28 | 1.8468 / 50.03 | element 4, asphere |
| 8 | 22.349 | 0.602 | air | asphere |
| 9 | -15.144 | 0.778 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -1.322 | 0.033 | air | asphere |
| 11 | -5.559 | 0.4 | 1.5855 / 29.91 | element 6, asphere |
| 12 | -10.027 | 0.382 | air | asphere |
| 13 | -2.963 | 0.299 | 1.5352 / 56.12 | element 7, asphere |
| 14 | 2.299 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3135E-01 | 1.1174E-02 | 5.3674E-03 | -1.9278E-03 | 1.2079E-03 | 1.5484E-03 | 4.3912E-04 | -7.3001E-04 |
| 2 | -9.9997E+01 | -4.0365E-03 | -1.5322E-03 | 4.5987E-03 | 3.1128E-04 | -3.1235E-03 | -6.5792E-04 | 9.2802E-04 |
| 3 | -3.4270E+01 | -2.6513E-02 | -1.4725E-03 | 6.3218E-03 | -1.8566E-03 | 1.9965E-03 | 4.2981E-05 | 3.3667E-04 |
| 4 | -4.7032E+00 | -6.2052E-03 | -3.4146E-03 | 7.3302E-03 | 1.1016E-03 | -9.2851E-04 | -1.1556E-03 | 6.1566E-03 |
| 5 | 1.4745E+01 | 7.5077E-03 | -4.2239E-02 | -2.4683E-02 | 3.5036E-03 | 8.5488E-03 | -2.3918E-03 | 1.2804E-03 |
| 6 | 2.4721E+01 | -7.4785E-03 | -3.4412E-02 | -4.9872E-03 | 4.4136E-03 | 3.0872E-03 | 5.1351E-04 | -1.7365E-03 |
| 7 | -4.9986E+00 | -6.7020E-02 | 1.1825E-02 | 4.2951E-03 | -1.6698E-04 | -3.5982E-04 | -4.6589E-05 | 1.3035E-05 |
| 8 | 9.8686E+01 | -5.6117E-02 | 5.7465E-03 | 1.4179E-03 | -1.7389E-04 | 1.3702E-04 | 2.0886E-04 | 1.4329E-05 |
| 9 | -1.0001E+02 | -2.8086E-02 | 2.9819E-03 | 1.6598E-03 | -1.1903E-03 | -9.5386E-05 | 3.3575E-05 | 1.5479E-07 |
| 10 | -3.3817E+00 | -5.2101E-02 | 1.7946E-02 | -2.6702E-04 | -1.9895E-04 | -4.6710E-05 | 4.1952E-06 | -2.6766E-06 |
| 11 | 2.8016E+00 | -1.2605E-02 | 2.3949E-04 | 5.4775E-05 | -1.2211E-05 | -1.2886E-06 | 9.4551E-07 | 3.7716E-07 |
| 12 | -3.7461E+01 | -1.1857E-02 | 2.0528E-04 | 4.4212E-05 | 3.4180E-06 | -1.0238E-06 | -9.6006E-08 | 5.6795E-08 |
| 13 | -1.8882E-01 | 2.6597E-03 | 2.6156E-03 | 2.5111E-05 | -1.5107E-05 | -8.1786E-07 | 1.8088E-08 | 1.1967E-08 |
| 14 | -1.4107E+01 | -2.2512E-02 | 3.5071E-03 | -4.9303E-04 | 1.8850E-05 | 9.4375E-07 | 1.2375E-08 | -5.3772E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.078 | mm | 0.0163 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Some aspheric terms were missing or misread in the file. All are now those of the patent.
