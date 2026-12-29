# Miniature camera lens, 5 elements, 4 mm

- lens: US8964309B2/example-8
- source: US8964309B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.2
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4 mm, with a half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 1.763 | 0.42 | 1.53048 / 55.71 | element 1, asphere |
| 3 | -70.382 | 0.18 | air | asphere |
| 4 | infinity | 0.28 | 1.63415 / 23.96 | element 2, asphere |
| 5 | 2.44 | 0.23 | air | asphere |
| 6 | 2.56 | 0.39 | 1.53048 / 55.71 | element 3, asphere |
| 7 | 10.768 | 0.81 | air | asphere |
| 8 | -6.196 | 0.42 | 1.53048 / 55.71 | element 4, asphere |
| 9 | -1.29 | 0.52 | air | asphere |
| 10 | -2.256 | 0.29 | 1.53048 / 55.71 | element 5, asphere |
| 11 | 1.961 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.03 | -9.31991E-03 | 3.12876E-02 | -3.97384E-02 | 7.92459E-02 | 0 | 0 |
| 3 | 0 | 1.5038E-02 | 1.7057E-01 | -1.63996E-01 | 1.57748E-01 | 0 | 0 |
| 4 | 0 | -1.722E-02 | 3.49432E-01 | -3.58894E-01 | 1.06514E-01 | 0 | 0 |
| 5 | -22.077 | 2.899E-02 | 2.381E-01 | -2.11742E-01 | 1.39442E-02 | -2.79762E-03 | 0 |
| 6 | -31.26 | -1.61576E-02 | -1.0553E-01 | 1.52117E-01 | 5.66068E-03 | -4.86789E-02 | 0 |
| 7 | -170.624 | -9.56875E-02 | 1.77768E-02 | -5.06547E-02 | 7.2184E-02 | -1.19626E-02 | 0 |
| 8 | 0 | 1.09936E-02 | -3.49514E-02 | 2.98815E-02 | -2.1243E-02 | 4.55102E-03 | 0 |
| 9 | -5.24 | -6.49492E-02 | 7.11477E-02 | -2.32922E-02 | 3.82031E-03 | -4.18025E-04 | 0 |
| 10 | -3.19 | -7.03145E-02 | 2.40238E-02 | 2.28365E-04 | -8.24963E-04 | 8.57657E-05 | -2.79989E-06 |
| 11 | -17.47 | -7.36295E-02 | 2.72187E-02 | -8.6503E-03 | 1.73042E-03 | -2.097E-04 | 1.08011E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Aperture: the plots of the patent are labelled with this F-number.
