# Miniature camera lens, 6 elements, 3.907 mm, f/2.2

- lens: US9285568B2/example-12
- source: US9285568B2
- example: Example 12, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.907
- f_number: 2.2
- half_field_deg: 36.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 12 aspheric surfaces. The focal length is 3.907 mm at f/2.2, with a
half field of 36.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1. The patent lists the stop in front of it and prints no distance.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.215 | 0.586 | 1.5305 / 55.7 | element 1, asphere |
| 2 | -16.001 | 0.04 | air | asphere |
| 3 | -19.914 | 0.689 | 1.5305 / 55.7 | element 2, asphere |
| 4 | -1.894 | 0.04 | air | asphere |
| 5 | 110.845 | 0.174 | 1.6504 / 21.54 | element 3, asphere |
| 6 | 2.034 | 0.41 | air | asphere |
| 7 | -2.037 | 0.34 | 1.5305 / 55.7 | element 4, asphere |
| 8 | -2.418 | 0.04 | air | asphere |
| 9 | 3.154 | 0.4 | 1.6504 / 21.54 | element 5, asphere |
| 10 | 6.321 | 0.862 | air | asphere |
| 11 | 2.485 | 0.416 | 1.5305 / 55.7 | element 6, asphere |
| 12 | 1.137 | 0.213 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.69086 | 9.56192E-03 | -4.89387E-02 | -1.19331E-02 | -3.56104E-03 | 0 |
| 2 | 7.76372 | -2.17577E-03 | -6.49003E-02 | 2.29409E-02 | -1.04127E-02 | 0 |
| 3 | 29.9254 | 8.50216E-02 | -2.17514E-02 | 3.40663E-02 | -1.71691E-02 | 0 |
| 4 | -25.8992 | -1.64728E-02 | 2.92108E-02 | -5.25552E-03 | -2.42607E-02 | 9.86832E-03 |
| 5 | -30 | -6.51574E-02 | -1.48804E-02 | 3.40029E-02 | -1.3166E-02 | 5.60362E-03 |
| 6 | -29.9988 | 7.37406E-04 | -2.07376E-02 | 3.72348E-02 | -6.29135E-03 | 7.25589E-03 |
| 7 | -3.69637 | 4.4141E-02 | 3.9251E-02 | -1.09568E-02 | 5.67624E-03 | -2.27384E-03 |
| 8 | -0.553028 | 1.39339E-02 | 5.79893E-02 | 3.6992E-03 | 1.13789E-03 | -3.54903E-03 |
| 9 | -11.3375 | -3.23746E-02 | 1.145E-02 | -5.05187E-03 | 2.42356E-03 | -7.35152E-04 |
| 10 | -30 | -1.25811E-02 | -9.91519E-03 | 7.52712E-03 | -1.88064E-03 | 4.19551E-05 |
| 11 | -29.9996 | -2.08204E-01 | 4.24484E-02 | 3.75553E-03 | -3.52807E-03 | 5.01065E-04 |
| 12 | -6.59703 | -9.45557E-02 | 2.98475E-02 | -7.19328E-03 | 1.00713E-03 | -7.18496E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.907 | mm | 0.0156 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
