# Miniature camera lens, 6 elements, 7.17 mm, f/1.6

- lens: US9753258B2/example-2
- source: US9753258B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.17
- f_number: 1.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of seven
optical elements". It has 6 elements and 14 aspheric surfaces. The focal length is 7.17 mm at f/1.6,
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
| 1 | infinity | -0.699 | air | stop |
| 2 | 3.245 | 1.147 | 1.544 / 55.57 | element 1, asphere |
| 3 | -99 | 0.03 | air | asphere |
| 4 | 3.792 | 0.3 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.323 | 0.686 | air | asphere |
| 6 | 20 | 0.701 | 1.535 / 55.66 | element 3, asphere |
| 7 | -47.334 | 0.368 | air | asphere |
| 8 | infinity | 0.802 | 1.535 / 55.66 | asphere |
| 9 | infinity | 0.475 | air | asphere |
| 10 | -8.949 | 0.666 | 1.544 / 55.57 | element 4, asphere |
| 11 | -2.732 | 0.03 | air | asphere |
| 12 | -19.039 | 1.219 | 1.614 / 25.58 | element 5, asphere |
| 13 | 99 | 0.524 | air | asphere |
| 14 | -99 | 0.723 | 1.535 / 55.66 | element 6, asphere |
| 15 | 3.189 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.801 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.947E-03 | -4.505E-04 | 1.258E-04 | -6.339E-06 | 0 | 0 | 0 |
| 3 | 0 | 2.585E-03 | 8.311E-04 | -2.373E-04 | 1.756E-05 | 0 | 0 | 0 |
| 4 | 0 | -4.119E-02 | 1.244E-02 | -2.363E-03 | 1.869E-04 | 0 | 0 | 0 |
| 5 | 0 | -4.92E-02 | 1.294E-02 | -2.557E-03 | 1.783E-04 | 4.914E-06 | 0 | 0 |
| 6 | 0 | -2.655E-03 | -1.884E-03 | 3.915E-04 | -8.979E-05 | 0 | 0 | 0 |
| 7 | 0 | -1.256E-02 | -6.177E-04 | -8.713E-06 | 1.463E-05 | 0 | 0 | 0 |
| 8 | 0 | -2.199E-02 | -3.426E-04 | 2.741E-04 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.72E-02 | -1.046E-03 | 1.767E-05 | 0 | 0 | 0 | 0 |
| 10 | 0 | -1.034E-02 | 3.37E-03 | -9.397E-04 | 5.903E-05 | 0 | 0 | 0 |
| 11 | -1.704 | 3.167E-03 | 2.014E-03 | -5.353E-04 | 4.149E-05 | 0 | 0 | 0 |
| 12 | 0 | 4.398E-03 | -3.017E-04 | -1.042E-03 | 3.045E-04 | -4.088E-05 | 2.086E-06 | 0 |
| 13 | 0 | 5.327E-03 | -4.174E-03 | 8.852E-04 | -1.142E-04 | 8.88E-06 | -3.822E-07 | 7.074E-09 |
| 14 | 0 | -2.625E-02 | 1.062E-03 | 3.872E-04 | -5.232E-05 | 2.682E-06 | -5.775E-08 | 3.502E-10 |
| 15 | -7.085 | -1.987E-02 | 2.523E-03 | -2.293E-04 | 1.391E-05 | -4.719E-07 | 6.572E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.17 | mm | 0.0287 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
