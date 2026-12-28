# Wide-angle lens, 7 elements, 2.2 mm, f/2.3

- lens: US9323031B2/example-7
- source: US9323031B2
- example: Example 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2.3
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 2.2 mm at f/2.3, with a half field of 53
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.5325 | 1.32 | 1.7433 / 49.33 | element 1, asphere |
| 2 | 4.0192 | 1.34 | air | asphere |
| 3 | 10.194 | 1 | 1.7432 / 49.34 | element 2 |
| 4 | 2.6618 | 1.08 | air |  |
| 5 | 20.8193 | 2.99 | 1.92286 / 20.88 | element 3 |
| 6 | -20.8193 | 0.28 | air |  |
| 7 | 5.2331 | 1.08 | 1.7552 / 27.51 | element 4 |
| 8 | 3.1768 | 0.24 | air |  |
| 9 | 4.1136 | 3.18 | 1.58913 / 61.14 | element 5 |
| 10 | -4.1136 | 0.16 | air |  |
| 11 | infinity | 1.05 | air | stop |
| 12 | 4.7847 | 2.44 | 1.497 / 81.54 | element 6 |
| 13 | -4.7847 | 0.15 | air |  |
| 14 | -3.4471 | 1.31 | 1.95906 / 17.47 | element 7 |
| 15 | -6.5834 | 0.49 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.54732E-02 | -1.881666E-02 | 1.340662E-02 | -8.804507E-04 | -1.963644E-03 | 2.325839E-04 | 2.377615E-04 |
| 2 | 0 | 1.35393E-02 | 1.61317E-02 | -7.068295E-02 | 8.497499E-02 | -3.533114E-02 | 3.501855E-03 | -3.339186E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.281721E-05 | -1.913305E-05 | 2.636222E-06 | 1.064677E-06 | -1.538042E-07 | -2.980324E-08 | 2.409849E-09 |
| 2 | 1.732856E-03 | 1.386413E-03 | -4.565792E-04 | -3.682245E-04 | 9.553801E-05 | 4.0038E-05 | -1.772752E-06 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 1.327585E-09 | -2.048514E-10 | 6.940348E-12 | 9.328899E-14 |
| 2 | -6.335444E-06 | 3.361039E-07 | 4.519371E-07 | -6.787867E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
