# Camera lens, 12 elements, 12.499 mm, f/1.56

- lens: US9239452B2/example-2
- source: US9239452B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.499
- f_number: 1.56
- half_field_deg: 20.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 12.499 mm at
f/1.56, with a half field of 20.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.254 | 4.39 | 1.497 / 81.6 | element 1 |
| 2 | 587.302 | 0.1 | air |  |
| 3 | 32.734 | 1.4 | 1.8 / 29.9 | element 2 |
| 4 | 23.371 | 6.8 | 1.497 / 81.6 | element 3 |
| 5 | 318.238 | 5.685 | air |  |
| 6 | -114.452 | 1 | 1.60562 / 43.7 | element 4 |
| 7 | 11.866 | 4.483 | air |  |
| 8 | -26.375 | 2 | 1.51742 / 52.4 | element 5 |
| 9 | 14.492 | 3 | 1.84666 / 23.8 | element 6 |
| 10 | 56.659 | 22.046 | air |  |
| 11 | infinity | 1.954 | air | stop |
| 12 | 19.582 | 8.1 | 1.497 / 81.6 | element 7 |
| 13 | -9.337 | 2.44 | 1.48749 / 70.2 | element 8 |
| 14 | -30.275 | 0.808 | air |  |
| 15 | -16.285 | 4 | 1.62004 / 36.3 | element 9 |
| 16 | -32.597 | 4.554 | air |  |
| 17 | 12.868 | 6.5 | 1.56865 / 58.6 | element 10, asphere |
| 18 | -21.403 | 1.604 | air | asphere |
| 19 | -24.134 | 3 | 1.69895 / 30.1 | element 11 |
| 20 | 9.794 | 1.651 | air |  |
| 21 | 12.971 | 4.339 | 1.7725 / 49.6 | element 12 |
| 22 | -101.969 | 8 | air |  |
| 23 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 17 | 0.02879 | -1.968E-05 | -2.533E-07 | 4.861E-09 | -1.032E-10 | -7.857E-14 | -3.591E-17 | -1.3E-20 |
| 18 | 3.84403 | 1.282E-04 | 5.017E-08 | -1.304E-09 | -5.418E-13 | -1.148E-16 | -1.113E-20 | 2.487E-24 |

| surface | A18 |
|---|---|
| 17 | -4.125E-24 |
| 18 | 1.792E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.499 | mm | 0.05 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
