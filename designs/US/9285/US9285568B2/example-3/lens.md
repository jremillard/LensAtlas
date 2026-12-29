# Miniature camera lens, 6 elements, 3.707 mm, f/2.2

- lens: US9285568B2/example-3
- source: US9285568B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.707
- f_number: 2.2
- half_field_deg: 38.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 10 aspheric surfaces. The focal length is 3.707 mm at f/2.2, with a
half field of 38.09 degrees.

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
- Half field: 38.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.567 | 0.334 | 1.5346 / 56.27 | element 1, asphere |
| 2 | 4.576 | 0.1 | air |  |
| 3 | 8.009 | 0.36 | 1.5346 / 56.27 | element 2 |
| 4 | -12.74 | 0.134 | air | asphere |
| 5 | -17.909 | 0.355 | 1.6349 / 23.89 | element 3, asphere |
| 6 | 4.666 | 0.4 | air | asphere |
| 7 | 10.252 | 0.4 | 1.6349 / 23.89 | element 4, asphere |
| 8 | 4.552 | 0.22 | air | asphere |
| 9 | 3.193 | 0.533 | 1.5346 / 56.27 | element 5, asphere |
| 10 | -2.157 | 0.488 | air | asphere |
| 11 | -3.233 | 0.41 | 1.5346 / 56.27 | element 6, asphere |
| 12 | 2.1 | 0.21 | air | asphere |
| 13 | infinity | 0.1 | 1.5168 / 64.19 |  |
| 14 | infinity | 0.455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.316839 | 0 | -1.85038E-02 | 0 | 2.04586E-02 | 0 | -9.99404E-02 | 0 |
| 4 | 0 | 0 | -2.94365E-02 | 0 | -3.43413E-02 | 0 | -7.82575E-02 | 0 |
| 5 | 13.014 | 1.67935E-02 | -8.35766E-02 | -1.23588E-01 | 7.23961E-01 | -1.52473E+00 | 1.35182E+00 | -5.16077E-01 |
| 6 | 0 | 6.50591E-03 | -1.16122E-02 | -1.74826E-02 | 2.47644E-02 | 7.07488E-02 | 1.53671E-02 | -2.26736E-01 |
| 7 | 23.746 | 3.62455E-04 | -1.14859E-01 | -7.01387E-02 | 1.59182E-01 | 1.05441E-01 | -3.14E-01 | 2.19676E-01 |
| 8 | 0 | -7.17771E-03 | -2.42079E-01 | 1.17782E-01 | -2.93887E-02 | -5.98547E-03 | 3.20272E-02 | 8.45865E-03 |
| 9 | 0 | -3.34741E-02 | -5.18223E-02 | 5.40343E-02 | -5.95705E-02 | 1.48315E-03 | 1.21028E-02 | 1.0921E-02 |
| 10 | 0 | -4.01035E-02 | 1.42989E-01 | 1.74519E-02 | -2.69365E-02 | -4.21555E-03 | 5.83557E-04 | 1.11056E-03 |
| 11 | -0.689277 | -1.90884E-01 | 8.46493E-02 | 9.44565E-03 | 5.75352E-03 | -5.06084E-04 | -6.45521E-04 | -2.63195E-04 |
| 12 | -72.6036 | 1.8324E-01 | -3.4344E-01 | 2.21386E-01 | -5.19348E-02 | -5.53828E-03 | 2.95838E-03 | 3.03893E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 1.27716E-01 | 0 | -8.54374E-02 |
| 4 | 8.7171E-02 | 0 | -4.59363E-02 |
| 5 | 7.92295E-02 | 0 | 0 |
| 6 | 1.75149E-01 | 0 | 0 |
| 7 | -6.05032E-02 | 0 | 0 |
| 8 | -1.31169E-02 | 0 | 0 |
| 9 | -5.0083E-03 | -3.33923E-03 | 1.34052E-03 |
| 10 | 5.22803E-04 | -3.64735E-05 | -1.04531E-04 |
| 11 | -1.00318E-04 | 0 | 0 |
| 12 | -1.41665E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.707 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
