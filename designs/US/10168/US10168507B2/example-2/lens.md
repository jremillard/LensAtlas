# Camera lens, 9 elements, 48.5 mm, f/2.06

- lens: US10168507B2/example-2
- source: US10168507B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.5
- f_number: 2.06
- half_field_deg: 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 48.5 mm at f/2.06, with a half field of 16.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.462 | 4 | 1.744 / 44.8 | element 1 |
| 2 | -401.938 | 0.4 | air |  |
| 3 | 24.675 | 3.75 | 1.744 / 44.8 | element 2 |
| 4 | 36.318 | 1.43 | air |  |
| 5 | -2851164.75 | 1.05 | 1.6398 / 34.5 | element 3 |
| 6 | 16.989 | 4.39 | air |  |
| 7 | infinity | 2.49 | air | stop |
| 8 | infinity | 2.5 | 1.4971 / 81.6 | element 4, asphere |
| 9 | -31.467 | 1.44 | air | asphere |
| 10 | -20.256 | 0.76 | 1.68893 / 31.1 | element 5 |
| 11 | 20.256 | 6.3 | 1.883 / 39.2 | element 6 |
| 12 | -21.575 | 2.5 | air |  |
| 13 | 101.467 | 0.9 | 1.51742 / 52.4 | element 7 |
| 14 | 18.492 | 10.24 | air |  |
| 15 | -51.599 | 1.11 | 1.54072 / 47.2 | element 8 |
| 16 | 26.074 | 5.8 | 1.72916 / 54.7 | element 9 |
| 17 | -36.427 | 20 | air |  |
| 18 | infinity | 2.85 | 1.51742 / 52.4 |  |
| 19 | infinity | 1.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 4.3707006E-05 | -3.2969457E-05 | 9.270976E-06 | -8.8165438E-07 | -5.2095182E-08 | 8.3173818E-09 | 9.9225471E-10 |
| 9 | 0 | 8.9423218E-05 | -3.4636238E-05 | 1.0640833E-05 | -1.3156012E-06 | 1.2873148E-09 | 1.0885268E-08 | 4.4475421E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 8 | -2.9447457E-13 | -1.2759594E-11 | -1.1892807E-12 | -4.2710521E-14 | 1.4797878E-14 | 2.0250791E-15 | 8.7049377E-17 |
| 9 | -6.2069306E-11 | -1.0918216E-11 | -3.1518599E-13 | 3.8125232E-14 | 1.3297291E-14 | 2.4707931E-16 | 2.3636168E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 8 | -1.4340354E-17 | -3.9022476E-18 | 2.8086059E-19 |
| 9 | -1.0778452E-17 | -1.1037857E-18 | 1.0612794E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.5 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
