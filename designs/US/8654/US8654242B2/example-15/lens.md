# Miniature camera lens, 5 elements, 3.834 mm, f/2.8

- lens: US8654242B2/example-15
- source: US8654242B2
- example: Numerical Example 15, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.834
- f_number: 2.8
- half_field_deg: 37.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.834 mm at f/2.8, with a half field of 37.75 degrees.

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
- Half field: 37.751 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.864 | 0.54 | 1.5447 / 56.15 | element 1, asphere |
| 3 | 83.306 | 0.05 | air | asphere |
| 4 | 2.997 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.481 | 0.604 | air | asphere |
| 6 | 12.22 | 1.043 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.232 | 0.286 | air | asphere |
| 8 | -1.841 | 0.6 | 1.583 / 29.9 | element 4, asphere |
| 9 | -0.988 | 0.167 | air | asphere |
| 10 | -12.155 | 0.5 | 1.583 / 29.9 | element 5, asphere |
| 11 | 1.087 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.209 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.47074 | 1.3827E-02 | 2.7706E-02 | 8.7401E-03 | 4.1316E-03 | 9.1486E-03 | -1.3236E-02 |
| 3 | 30 | 5.4904E-02 | 4.1399E-02 | 3.1375E-02 | 1.1703E-01 | -2.1565E-01 | 1.3145E-01 |
| 4 | -3.1078 | -8.6803E-02 | 5.0654E-02 | 4.338E-03 | 1.3106E-02 | -3.0471E-02 | 9.3149E-03 |
| 5 | -3.3921 | -8.6012E-03 | 2.1701E-02 | -2.2325E-02 | 3.9548E-02 | -3.5315E-02 | 1.3109E-02 |
| 6 | 30 | -8.804E-04 | -1.075E-02 | 1.0262E-02 | -3.5264E-03 | 5.5161E-04 | 8.1402E-06 |
| 7 | -0.24882 | 5.8941E-03 | -9.1961E-03 | 3.1482E-03 | 1.946E-03 | -1.0809E-03 | 2.3742E-04 |
| 8 | -0.093573 | 8.4262E-03 | 2.4177E-02 | 3.2111E-03 | -2.3055E-03 | -3.4532E-05 | 1.0951E-04 |
| 9 | -3.8208 | -8.3132E-02 | 5.2797E-02 | -9.4049E-03 | 1.2828E-03 | -3.3834E-04 | 4.295E-05 |
| 10 | 16.256 | -7.6116E-02 | 1.4095E-02 | 1.0847E-03 | -8.163E-04 | 2.3551E-04 | -2.8127E-05 |
| 11 | -6.5072 | -5.4925E-02 | 1.6671E-02 | -4.2152E-03 | 6.3281E-04 | -4.4359E-05 | 8.6658E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.834 | mm | 0.0153 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.005 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
