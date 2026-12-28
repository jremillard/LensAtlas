# Miniature camera lens, 6 elements, 4.78 mm, f/2.3

- lens: US9341822B2/example-5
- source: US9341822B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 2.3
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.78 mm at f/2.3, with a half field of 36.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.82 | 0.391 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.832 | 0.101 | air | stop, asphere |
| 3 | 3.266 | 0.626 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -4.128 | 0.03 | air | asphere |
| 5 | 8.443 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 4.195 | 1.266 | air | asphere |
| 7 | -2.233 | 0.373 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.728 | 0.01 | air | asphere |
| 9 | 2.598 | 0.518 | 1.6142 / 26 | element 5, asphere |
| 10 | 2.263 | 0.425 | air | asphere |
| 11 | -2.612 | 0.49 | 1.5346 / 56.1 | element 6, asphere |
| 12 | -325.335 | 0.04 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.803 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.756E-02 | 6.966E-03 | -6.001E-02 | 4.784E-02 | -9.244E-04 | -1.503E-02 | 5.154E-03 |
| 2 | 0 | -7.256E-02 | -8.029E-02 | -1.447E-02 | 2.822E-02 | 5.017E-02 | -5.749E-02 | 1.506E-02 |
| 3 | 0 | 5.347E-02 | -6.03E-02 | -1.115E-04 | 7.713E-03 | 2.072E-02 | -1.472E-02 | -2.467E-03 |
| 4 | 0 | 1.71E-02 | -1.536E-03 | 5.693E-03 | -1.73E-02 | 4.608E-03 | -8.975E-04 | -1.305E-03 |
| 5 | 0 | -1.388E-01 | 2.945E-02 | -1.784E-03 | 5.741E-04 | 1.364E-02 | -9.545E-03 | 2.093E-03 |
| 6 | 0 | -1.348E-01 | 4.218E-02 | -7.409E-04 | 1.474E-03 | -4.458E-03 | 7.595E-03 | -2.58E-03 |
| 7 | 0 | 1.215E-01 | -9.862E-02 | 7.588E-02 | -7.883E-02 | 5.363E-02 | -2.323E-02 | 4.465E-03 |
| 8 | 0 | 6.557E-02 | 1.334E-02 | -6.731E-03 | 2.039E-03 | -5.18E-03 | 1.818E-03 | 3.54E-05 |
| 9 | 0 | -1.767E-01 | 3.036E-02 | 3.829E-03 | -7.507E-03 | 1.041E-03 | 1.348E-04 | -4.949E-05 |
| 10 | 0 | -1.823E-01 | 4.478E-02 | -1.096E-02 | 1.154E-03 | 2.537E-04 | -6.993E-05 | 2.705E-06 |
| 11 | 0 | -9.793E-03 | 1.721E-02 | -3.29E-03 | 5.562E-04 | -7.907E-05 | 2.557E-06 | 3.473E-07 |
| 12 | 0 | -3.084E-02 | 2.134E-02 | -5.751E-03 | 5.647E-04 | 1.259E-05 | -5.851E-06 | 2.761E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
