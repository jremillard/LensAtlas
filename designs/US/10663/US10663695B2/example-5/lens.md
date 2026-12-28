# Miniature camera lens, 6 elements, 3.93 mm, f/1.7

- lens: US10663695B2/example-5
- source: US10663695B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 1.7
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.93 mm at f/1.7, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4898 | air | stop |
| 2 | 1.5081 | 0.6956 | 1.497 / 81.56 | element 1, asphere |
| 3 | 4.4484 | 0.025 | air | asphere |
| 4 | 2.3172 | 0.2862 | 1.661 / 20.37 | element 2, asphere |
| 5 | 2.165 | 0.4495 | air | asphere |
| 6 | 27.6538 | 0.22 | 1.661 / 20.37 | element 3, asphere |
| 7 | 11.2028 | 0.0488 | air | asphere |
| 8 | -4.7203 | 1.0714 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.4352 | 0.0341 | air | asphere |
| 10 | 7.6514 | 0.3502 | 1.614 / 25.58 | element 5, asphere |
| 11 | 4.1444 | 0.2653 | air | asphere |
| 12 | 7.2357 | 0.3938 | 1.535 / 55.66 | element 6, asphere |
| 13 | 1.4161 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.320831E-02 | 2.013111E-01 | -4.827703E-01 | 6.662979E-01 | -5.281275E-01 | 2.242762E-01 | -4.082081E-02 |
| 3 | 0 | -2.553746E-01 | 7.794711E-01 | -1.620662E+00 | 2.199911E+00 | -1.859366E+00 | 8.731784E-01 | -1.718792E-01 |
| 4 | 0 | -2.541814E-01 | 8.289962E-01 | -1.941274E+00 | 2.963705E+00 | -2.752774E+00 | 1.394164E+00 | -2.808483E-01 |
| 5 | 0 | -2.873361E-02 | 1.195416E-01 | -2.887159E-01 | 3.675267E-01 | -5.155795E-02 | -3.546526E-01 | 2.582897E-01 |
| 6 | 0 | -7.606895E-02 | -8.194382E-01 | 2.891252E+00 | -6.755415E+00 | 8.881318E+00 | -6.594661E+00 | 2.194995E+00 |
| 7 | 0 | -1.463918E-01 | 1.057962E-01 | -6.56524E-01 | 1.409561E+00 | -1.639228E+00 | 9.663928E-01 | -2.033226E-01 |
| 8 | 0 | 1.984946E-02 | -9.55005E-02 | 2.228116E-01 | -1.723669E-01 | 6.275359E-02 | -1.016701E-02 | 1.307597E-04 |
| 9 | -6.665829 | -2.395451E-01 | 2.123476E-01 | -2.065946E-01 | 1.829152E-01 | -8.603633E-02 | 1.958032E-02 | -1.812259E-03 |
| 10 | -1 | 2.098548E-02 | -2.836738E-01 | 2.858493E-01 | -1.616862E-01 | 4.699812E-02 | -5.725752E-03 | 1.528488E-04 |
| 11 | -1 | -3.91925E-03 | -2.193413E-01 | 2.122612E-01 | -1.100322E-01 | 3.383471E-02 | -5.737454E-03 | 4.102837E-04 |
| 12 | 0 | -4.968877E-01 | 3.614903E-01 | -1.306396E-01 | 2.749315E-02 | -3.414733E-03 | 2.329653E-04 | -6.761688E-06 |
| 13 | -9.684518 | -2.352121E-01 | 1.551896E-01 | -5.62132E-02 | 1.172827E-02 | -1.410254E-03 | 9.187881E-05 | -2.540851E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 3.24 | mm | 0.0648 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
