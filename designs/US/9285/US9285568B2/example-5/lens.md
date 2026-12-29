# Miniature camera lens, 6 elements, 3.706 mm, f/2.2

- lens: US9285568B2/example-5
- source: US9285568B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.706
- f_number: 2.2
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 10 aspheric surfaces. The focal length is 3.706 mm at f/2.2, with a
half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.549 | 0.362 | 1.5346 / 56.27 | element 1, asphere |
| 2 | -14.091 | 0.068 | air |  |
| 3 | -4.787 | 0.32 | 1.5346 / 56.27 | element 2 |
| 4 | -7.059 | 0.197 | air | asphere |
| 5 | -4.058 | 0.325 | 1.6349 / 23.89 | element 3, asphere |
| 6 | 114.828 | 0.372 | air | asphere |
| 7 | -5.338 | 0.4 | 1.6349 / 23.89 | element 4, asphere |
| 8 | -14.15 | 0.22 | air | asphere |
| 9 | 4.292 | 0.533 | 1.5346 / 56.27 | element 5, asphere |
| 10 | -2.154 | 0.488 | air | asphere |
| 11 | -4.654 | 0.41 | 1.5346 / 56.27 | element 6, asphere |
| 12 | 2.079 | 0.21 | air | asphere |
| 13 | infinity | 0.1 | 1.5168 / 64.19 |  |
| 14 | infinity | 0.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.316839 | 0 | -1.89575E-02 | 0 | 4.13503E-02 | 0 | -1.79564E-01 | 0 |
| 4 | 0 | 0 | -7.99584E-02 | 0 | 2.58161E-02 | 0 | -1.27733E-01 | 0 |
| 5 | 13.014 | 3.41011E-03 | -6.24877E-03 | -1.94269E-01 | 7.2276E-01 | -1.37208E+00 | 1.38845E+00 | -5.69225E-01 |
| 6 | 0 | -2.51621E-03 | 5.94276E-02 | 8.43513E-03 | -4.05439E-03 | 2.80757E-02 | 3.2334E-02 | -1.29356E-01 |
| 7 | 23.746 | 3.96524E-03 | -3.6999E-02 | -3.3937E-02 | 9.9358E-02 | 5.76141E-02 | -2.9289E-01 | 2.50461E-01 |
| 8 | 0 | 3.91247E-03 | -2.13266E-01 | 1.44862E-01 | -4.02314E-02 | -2.71531E-02 | 2.51797E-02 | 1.126E-02 |
| 9 | 0 | -2.32041E-02 | -1.22432E-01 | 1.20907E-01 | -6.52192E-02 | -1.39564E-02 | 8.5218E-03 | 1.32291E-02 |
| 10 | 0 | -4.4602E-02 | 1.61603E-01 | -9.10992E-03 | -3.71443E-02 | -3.71645E-03 | 3.986E-03 | 2.56531E-03 |
| 11 | -0.689277 | -1.13167E-01 | 5.92034E-02 | 8.74854E-03 | -4.73814E-04 | -1.27339E-03 | -1.60953E-04 | 2.45139E-06 |
| 12 | -72.6036 | 3.11514E-01 | -4.89154E-01 | 2.93909E-01 | -6.06625E-02 | -1.15245E-02 | 4.24793E-03 | 9.57385E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 2.63741E-01 | 0 | -1.78089E-01 |
| 4 | 1.98534E-01 | 0 | -1.39431E-01 |
| 5 | 4.17275E-02 | 0 | 0 |
| 6 | 1.06112E-01 | 0 | 0 |
| 7 | -7.09019E-02 | 0 | 0 |
| 8 | -8.83759E-03 | 0 | 0 |
| 9 | -2.35691E-03 | -2.60038E-03 | 4.7498E-04 |
| 10 | 7.06439E-04 | -2.26071E-04 | -2.37064E-04 |
| 11 | 1.75406E-05 | 0 | 0 |
| 12 | -3.06324E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.706 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
