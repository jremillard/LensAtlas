# Camera lens, 10 elements, 24.527 mm, f/2.38

- lens: US10416410B2/example-4
- source: US10416410B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.527
- f_number: 2.38
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 24.527 mm at f/2.38, with a half field of
31.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.97844 | 1.5 | 1.755 / 52.32 | element 1 |
| 2 | 13.25118 | 8.093 | air |  |
| 3 | 26.09458 | 5.01 | 1.6968 / 55.53 | element 2 |
| 4 | -20.08539 | 1.5 | 1.51633 / 64.14 | element 3 |
| 5 | -102.16112 | 4.077 | air |  |
| 6 | infinity | 5.614 | air | stop |
| 7 | -480.18473 | 1.3 | 1.85135 / 40.1 | element 4, asphere |
| 8 | 41.79826 | 0.492 | air | asphere |
| 9 | 285.69331 | 4.707 | 1.83481 / 42.72 | element 5 |
| 10 | -10.25301 | 0.91 | 1.69895 / 30.13 | element 6 |
| 11 | 61.82409 | 3.183 | 1.883 / 40.76 | element 7 |
| 12 | -24.9053 | 2.664 | air |  |
| 13 | -66.54907 | 1.75 | 1.713 / 53.87 | element 8, asphere |
| 14 | 142.08786 | 5.359 | air | asphere |
| 15 | infinity | 1.01 | 1.5927 / 35.31 | element 9 |
| 16 | 19.5285 | 4.5 | 1.755 / 52.32 | element 10 |
| 17 | 242.35915 | 13.149 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 4.6905019E-04 | -9.1730786E-05 | 3.9819032E-06 | -1.5212145E-06 | 5.6798443E-09 | 3.4981423E-08 | -1.7880681E-08 |
| 8 | 0 | 4.3531826E-04 | 5.3426371E-07 | -9.4447434E-06 | -4.2562299E-07 | 2.3711352E-07 | -6.5993836E-08 | 3.1329666E-09 |
| 13 | 0 | 2.6885318E-04 | -1.0112951E-04 | 1.4146503E-04 | -6.6895881E-05 | 2.3542587E-05 | -4.2557659E-06 | -5.4276345E-07 |
| 14 | 0 | 4.9327168E-04 | -3.7547267E-04 | 2.3159769E-04 | -1.9724966E-05 | -1.834847E-05 | 5.3047345E-06 | 3.6488021E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 7 | 1.4385555E-09 | 1.0850454E-10 | 1.4003008E-11 | -4.4461725E-13 | -1.2997858E-13 | -4.9436678E-14 | -4.0134166E-15 |
| 8 | -1.6390885E-10 | 9.0490838E-11 | 5.0973906E-12 | 1.0714459E-12 | -3.1761927E-13 | -3.6099197E-14 | 5.439823E-15 |
| 13 | 3.79219E-07 | -3.718762E-08 | -8.3844534E-09 | 1.7692189E-09 | 3.7091146E-11 | -2.9853401E-11 | 1.0023394E-12 |
| 14 | -2.022744E-07 | 2.009408E-08 | 2.7072678E-09 | -5.2913184E-10 | -4.3293031E-12 | 5.4664788E-12 | -1.8953565E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 7 | -4.6353567E-16 | 9.4133237E-17 | 4.9314373E-17 | -4.9350539E-18 |
| 8 | -2.6183355E-16 | 3.9044277E-17 | -2.0940941E-19 | -1.7744135E-19 |
| 13 | 2.2791973E-13 | -1.365977E-14 | -6.786169E-16 | 5.1918944E-17 |
| 14 | -2.3457025E-14 | 1.3751861E-15 | 2.6214104E-17 | -2.1533542E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.527 | mm | 0.0981 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
