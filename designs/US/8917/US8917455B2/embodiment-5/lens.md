# Miniature camera lens, 7 elements, 3.754 mm, f/3.2

- lens: US8917455B2/embodiment-5
- source: US8917455B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.754
- f_number: 3.2
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Variable power optical system and
image pickup apparatus having the same". It has 7 elements and 12 aspheric surfaces. The focal
length is 3.754 mm at f/3.2, with a half field of 41.45 degrees.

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
- Half field: 41.4495 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.5181 | 0.4 | 1.9027 / 31 | element 1, asphere |
| 2 | 2.6859 | 0.5841 | air | asphere |
| 3 | 3.9263 | 0.7023 | 2.10223 / 16.77 | element 2, asphere |
| 4 | 6.3251 | 3.975 | air | asphere |
| 5 | 2.3656 | 0.8877 | 1.59201 / 67.02 | element 3, asphere |
| 6 | -19.9615 | 0.2 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 5.6753 | 0.6799 | 1.85135 / 40.1 | element 4, asphere |
| 9 | -8.0095 | 0.5194 | 1.82114 / 24.06 | element 5 |
| 10 | 5.2122 | 1.006 | air | asphere |
| 11 | -4.755 | 0.4439 | 1.77377 / 47.17 | element 6, asphere |
| 12 | 241.8954 | 1.661 | air | asphere |
| 13 | -17.7526 | 1.002 | 1.58347 / 30.25 | element 7, asphere |
| 14 | -5.0153 | 0.2387 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -204.602 | 6.38593E-03 | -1.31082E-03 | 6.42265E-05 |
| 2 | 0.14 | -4.48908E-03 | 3.35561E-03 | -7.34479E-04 |
| 3 | -8.01 | -3.58577E-03 | 2.02086E-03 | -1.85601E-04 |
| 4 | -27.131 | -5.26129E-03 | 7.068E-04 | -5.83212E-05 |
| 5 | -1.224 | -2.34964E-04 | 1.88499E-08 | 3.10798E-04 |
| 6 | -178.856 | -8.86247E-03 | 7.81377E-03 | -1.534E-03 |
| 8 | 6.12 | 6.42116E-03 | 8.899E-03 | -2.09052E-03 |
| 10 | -38.05 | 7.18749E-02 | -5.04696E-03 | 1.13516E-02 |
| 11 | -3.616 | 4.31319E-03 | -1.04263E-03 | -3.5336E-03 |
| 12 | -1640587.993 | 1.96904E-02 | -4.81382E-03 | -6.24215E-04 |
| 13 | -5.864 | 5.12076E-03 | -1.13861E-03 | 9.49549E-05 |
| 14 | -2.353 | 1.15022E-02 | -2.74683E-03 | 1.78418E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.754 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.837 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4495 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.877318): printed BF 0.837 is the air distance to the image
  plane (spaces and plate add up to it); the paraxial focus of the data is 0.877.
