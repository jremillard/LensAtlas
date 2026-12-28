# Miniature camera lens, 6 elements, 7.17 mm, f/1.8

- lens: US9753258B2/example-4
- source: US9753258B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.17
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of seven
optical elements". It has 6 elements and 14 aspheric surfaces. The focal length is 7.17 mm at f/1.8,
with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.719 | air | stop |
| 2 | 3.101 | 1.008 | 1.544 / 55.57 | element 1, asphere |
| 3 | -105.032 | 0.03 | air | asphere |
| 4 | 3.948 | 0.3 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.4 | 1.035 | air | asphere |
| 6 | 20.838 | 1.018 | 1.535 / 55.66 | element 3, asphere |
| 7 | 17.123 | 0.107 | air | asphere |
| 8 | infinity | 0.749 | 1.535 / 55.66 | asphere |
| 9 | infinity | 0.211 | air | asphere |
| 10 | -68.431 | 0.708 | 1.544 / 55.57 | element 4, asphere |
| 11 | -3.096 | 0.094 | air | asphere |
| 12 | -16.277 | 1.059 | 1.614 / 25.58 | element 5, asphere |
| 13 | 99 | 0.798 | air | asphere |
| 14 | 60.929 | 0.677 | 1.535 / 55.66 | element 6, asphere |
| 15 | 3.116 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.729E-03 | -3.816E-04 | 1.019E-04 | 4.292E-06 | 0 | 0 | 0 |
| 3 | 0 | 2.789E-03 | 7.342E-04 | -1.432E-04 | 1.091E-06 | 0 | 0 | 0 |
| 4 | 0 | -3.857E-02 | 1.293E-02 | -2.327E-03 | 1.515E-04 | 0 | 0 | 0 |
| 5 | 0 | -4.53E-02 | 1.409E-02 | -2.391E-03 | 6.743E-05 | 3.066E-05 | 0 | 0 |
| 6 | 0 | -5.722E-03 | -1.1E-03 | 2.436E-04 | -6.109E-05 | 0 | 0 | 0 |
| 7 | 0 | -1.327E-02 | -6.278E-04 | -7.069E-05 | 3.817E-06 | 0 | 0 | 0 |
| 8 | 0 | -1.643E-02 | 3.976E-04 | 1.616E-04 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.791E-02 | -4.885E-04 | 1.51E-04 | 0 | 0 | 0 | 0 |
| 10 | 0 | -1.725E-02 | 3.09E-03 | -7.746E-04 | 5.45E-05 | 0 | 0 | 0 |
| 11 | -1.417 | 3.325E-03 | 2.141E-03 | -5.581E-04 | 4.065E-05 | 0 | 0 | 0 |
| 12 | 0 | 6.284E-03 | -2.754E-04 | -1.031E-03 | 3.059E-04 | -4.099E-05 | 2.021E-06 | 0 |
| 13 | 0 | 6.519E-03 | -4.211E-03 | 8.857E-04 | -1.144E-04 | 8.841E-06 | -3.832E-07 | 7.355E-09 |
| 14 | 0 | -2.745E-02 | 1.074E-03 | 3.881E-04 | -5.227E-05 | 2.675E-06 | -5.813E-08 | 3.794E-10 |
| 15 | -5.216 | -2.075E-02 | 2.598E-03 | -2.322E-04 | 1.39E-05 | -4.632E-07 | 6.269E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.17 | mm | 0.0287 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
