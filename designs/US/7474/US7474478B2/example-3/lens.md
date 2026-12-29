# Miniature camera lens, 4 elements, 4.69 mm, f/2.88

- lens: US7474478B2/example-3
- source: US7474478B2
- example: Example 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.69 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.268 | 1.05 | 1.5318 / 56 | element 1, asphere |
| 2 | -2.759 | 0.1 | air | asphere |
| 3 | 16.098 | 0.6 | 1.583 / 30 | element 2, asphere |
| 4 | 1.823 | 0.7 | air | asphere |
| 5 | -10.205 | 1.14 | 1.5318 / 56 | element 3, asphere |
| 6 | -1.5 | 0.1 | air | asphere |
| 7 | 3.58 | 0.72 | 1.5318 / 56 | element 4, asphere |
| 8 | 1.13 | 0.63 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.635096 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.80265 | -1.7194E-02 | 2.50615E-03 | -2.07914E-02 | 7.60132E-03 | 0 |
| 2 | -1.97876 | -1.8032E-03 | -1.97521E-02 | 1.23806E-02 | -6.58985E-03 | 0 |
| 3 | 17.0678 | -3.53785E-02 | 9.89517E-03 | 1.5873E-02 | -7.75782E-03 | 0 |
| 4 | -2.08066 | -2.37477E-02 | 1.54202E-02 | -5.14227E-04 | 2.69461E-03 | -1.44926E-03 |
| 5 | -50 | 5.43913E-02 | -3.13786E-02 | 9.67993E-03 | -1.63388E-03 | 1.53393E-04 |
| 6 | -5.58262 | -2.20273E-02 | 1.37175E-02 | -4.29377E-03 | 1.32089E-03 | -1.66477E-04 |
| 7 | -2.57765 | -9.77097E-02 | 2.02749E-02 | -7.36563E-04 | -1.38436E-04 | 8.84746E-06 |
| 8 | -5.03904 | -5.85518E-02 | 1.33492E-02 | -2.37193E-03 | 2.64882E-04 | -1.24587E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.815 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
