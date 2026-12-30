# Camera lens, 8 elements, 26.06 mm, f/2.88

- lens: US12360341B2/example-9
- source: US12360341B2
- example: Example 9, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.06
- f_number: 2.88
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera, and portable information
terminal apparatus". It has 8 elements and 2 aspheric surfaces. The focal length is 26.06 mm at
f/2.88, with a half field of 28.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.718 | 2.85 | 1.854 / 40.38 | element 1, asphere |
| 2 | 28.191 | 0.7 | 1.7888 / 28.43 | element 2 |
| 3 | 7.936 | 2.26 | air |  |
| 4 | -23.765 | 0.7 | 1.56732 / 42.82 | element 3 |
| 5 | 55.698 | 0.1 | air |  |
| 6 | 20.822 | 0.6 | 1.68893 / 31.07 | element 4 |
| 7 | 11.777 | 1.83 | 1.883 / 40.76 | element 5 |
| 8 | -139.566 | 1.2 | air |  |
| 9 | infinity | 1.2 | air | stop |
| 10 | 27.121 | 2.36 | 1.734 / 51.47 | element 6 |
| 11 | -8.707 | 0.6 | 1.54814 / 45.78 | element 7 |
| 12 | 36.884 | 1.1 | air |  |
| 13 | -18 | 1 | 1.861 / 37.1 | element 8 |
| 14 | -25.049 | 14.581 | air | asphere |
| 15 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.46254E-05 | -5.56469E-07 | 5.71488E-09 | -1.90619E-10 |
| 14 | 0 | 1.30813E-04 | -3.50965E-07 | 5.51796E-08 | -7.69857E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.06 | mm | 0.104 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
