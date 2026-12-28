# Miniature camera lens, 3 elements, 2.657 mm, f/2

- lens: US9753251B2/embodiment-2
- source: US9753251B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.657
- f_number: 2
- half_field_deg: 40.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.657 mm at
f/2, with a half field of 40.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.09475 | air | stop |
| 2 | 2.34707 | 1.0667 | 1.544 / 56.09 | element 1, asphere |
| 3 | -1.86351 | 0.45007 | air | asphere |
| 4 | -0.39266 | 0.23506 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.68328 | 0.025 | air | asphere |
| 6 | 1.15823 | 1.13559 | 1.544 / 56.09 | element 3, asphere |
| 7 | 2.9662 | 0.16168 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.13 |  |
| 9 | infinity | 0.70002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.106492 | -6.754296E-02 | 6.294665E-02 | -2.047452E-01 | -8.475698E-01 | 3.189158E+00 | -4.412462E+00 | 2.186575E+00 |
| 3 | 0.4299803 | -1.508778E-01 | 3.752543E-01 | -3.62959E+00 | 1.357648E+01 | -2.510172E+01 | 2.500327E+01 | -1.288695E+01 |
| 4 | -1.598743 | 1.275702E+00 | -7.907872E+00 | 2.819797E+01 | -5.467939E+01 | 6.205611E+01 | -4.132986E+01 | 1.50026E+01 |
| 5 | -2.757916 | 1.140281E-01 | -9.716749E-01 | 2.946014E+00 | -2.13909E+00 | -1.13876E+00 | 2.126069E+00 | -7.837237E-01 |
| 6 | -0.3519144 | -8.446172E-01 | 1.348178E+00 | -1.681777E+00 | 6.60941E-01 | 1.163367E+00 | -1.849423E+00 | 1.043454E+00 |
| 7 | -2.9645 | -8.658138E-02 | 9.974273E-02 | -1.529451E-01 | 1.319258E-01 | -6.499334E-02 | 1.814197E-02 | -2.664658E-03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 2.694394E+00 |
| 4 | -2.297431E+00 |
| 5 | 3.570174E-02 |
| 6 | -2.187935E-01 |
| 7 | 1.581428E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.657 | mm | 0.0106 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.849 | mm | 0.0228 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
