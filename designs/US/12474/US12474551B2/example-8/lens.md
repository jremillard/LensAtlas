# Camera lens, 11 elements, 29.194 mm, f/2.9

- lens: US12474551B2/example-8
- source: US12474551B2
- example: Example 8, TABLE-US-00029 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.194
- f_number: 2.9
- half_field_deg: 25.52
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 6 aspheric surfaces. The focal length is 29.194 mm at f/2.9, with a half field of
25.52 degrees.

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
- Half field: 25.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67.3911 | 1.29 | 1.51633 / 64.06 | element 1, asphere |
| 2 | 10.07842 | 2.505 | air | asphere |
| 3 | 31.05857 | 0.82 | 1.58313 / 59.37 | element 2 |
| 4 | 12.52622 | 3.959 | 1.7495 / 35.28 | element 3 |
| 5 | -75.60569 | 2.15 | air |  |
| 6 | infinity | 4.787 | air | stop |
| 7 | 67.03506 | 3.398 | 1.497 / 81.54 | element 4 |
| 8 | -19.39792 | 2.547 | air |  |
| 9 | -11.20208 | 1.403 | 1.77047 / 29.74 | element 5 |
| 10 | 26.88087 | 5.478 | 1.497 / 81.54 | element 6 |
| 11 | -16.12545 | 0.832 | air |  |
| 12 | 38.87657 | 4.959 | 1.67686 / 54.8 | element 7, asphere |
| 13 | -16.02165 | 2 | air | asphere |
| 14 | -435.70255 | 1.923 | 1.98613 / 16.48 | element 8 |
| 15 | -44.88585 | 0.5 | air |  |
| 16 | -56.64859 | 1.699 | 1.51602 / 56.81 | element 9 |
| 17 | -32.00739 | 0.85 | 1.90043 / 37.37 | element 10 |
| 18 | 19.2273 | 12.667 | air |  |
| 19 | 110.00175 | 4.636 | 1.58313 / 59.38 | element 11, asphere |
| 20 | -44.99952 | 19.325 | air | asphere |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.1622011E-05 | 0 | -3.3757918E-06 | 0 | 6.6052255E-08 | 0 | 6.6765253E-10 |
| 2 | 0 | -3.782652E-05 | 0 | -3.0426797E-06 | 0 | -2.0645317E-08 | 0 | 5.1126824E-09 |
| 12 | 0 | -1.6249935E-05 | 0 | -1.3169766E-07 | 0 | 2.5634962E-09 | 0 | -1.8504408E-11 |
| 13 | 0 | 4.0751714E-05 | 0 | -2.1889408E-07 | 0 | 4.1191584E-09 | 0 | -2.7541253E-11 |
| 19 | 0 | 1.541561E-05 | -1.2498514E-06 | -7.0169809E-09 | 7.3651317E-10 | 3.4002934E-10 | 3.1662388E-11 | 5.058136E-14 |
| 20 | 0 | 1.1757716E-05 | -6.1384342E-07 | 2.9685985E-09 | -2.4173763E-09 | 1.0357058E-10 | 1.4800031E-11 | 1.9936957E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.4842713E-11 | 0 | 1.2557083E-12 | 0 | -8.2810496E-15 | 0 |
| 2 | 0 | -2.1792257E-10 | 0 | 4.0250135E-12 | 0 | -2.7904566E-14 | 0 |
| 12 | 0 | 1.6803302E-13 | 0 | -3.2209765E-15 | 0 | 2.6682905E-17 | 0 |
| 13 | 0 | 1.2961044E-13 | 0 | -2.3903722E-15 | 0 | 2.2957749E-17 | 0 |
| 19 | 4.9811466E-15 | 4.0450391E-15 | -5.442814E-16 | 9.3095005E-18 | 2.3760854E-18 | -2.7850343E-19 | -3.3106356E-20 |
| 20 | 1.4512695E-13 | -3.8887908E-15 | -5.5223835E-16 | -1.3698012E-17 | 3.1949555E-18 | 1.0498428E-19 | -2.8635695E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 |
| 19 | 1.1067282E-21 | 2.4552496E-24 | 9.2158546E-24 |
| 20 | -2.5334929E-21 | 1.8357606E-22 | 5.1008987E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.194 | mm | 0.117 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.52 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
