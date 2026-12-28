# Miniature camera lens, 3 elements, 3.628 mm, f/3.63

- lens: US8427759B2/example-5
- source: US8427759B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.628
- f_number: 3.63
- half_field_deg: 25.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 3.628 mm at f/3.63, with a half field of 25.79 degrees.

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
- Half field: 25.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 0.822 | 0.5 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 1.689 | 0.371 | air | asphere |
| 4 | -3.009 | 0.3 | 1.6142 / 26 | element 2, asphere |
| 5 | 15.42 | 0.7326 | air | asphere |
| 6 | 1.62 | 0.6 | 1.6142 / 26 | element 3, asphere |
| 7 | 1.38 | 0.35 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.2 |  |
| 9 | infinity | 0.439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.9364151 | -1.986518E-01 | 1.380496E-01 | -4.78748E-01 | -7.87217E+00 | 0 | 0 | 0 |
| 3 | -3.087456 | 4.160485E-01 | -6.131399E-02 | 6.229271E+00 | -1.425891E+01 | 5.609518E+01 | 0 | 0 |
| 4 | 22.22221 | -6.004975E-01 | 2.685851E+00 | -1.048226E+01 | 2.188325E+01 | -1.370214E+01 | 0 | 0 |
| 5 | 0 | -7.592701E-01 | 3.334627E+00 | -9.723934E+00 | 1.684345E+01 | -1.501855E+01 | 5.845048E+00 | 0 |
| 6 | -10.35886 | -1.046718E-01 | -3.007844E-01 | 2.495829E-01 | 1.103298E-01 | -1.185574E-01 | -1.270811E-01 | 9.251858E-02 |
| 7 | -0.118299 | -4.108258E-01 | 7.541289E-02 | -4.932627E-03 | 5.622894E-03 | -1.129859E-02 | 3.010675E-03 | -4.223644E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.628 | mm | 0.0145 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
