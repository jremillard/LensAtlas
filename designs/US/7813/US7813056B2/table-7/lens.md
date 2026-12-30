# Miniature camera lens, 3 elements, 2.83 mm, f/2.4

- lens: US7813056B2/table-7
- source: US7813056B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens and camera system
including the same lens". It has 3 elements and 4 aspheric surfaces. The focal length is 2.83 mm at
f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.74 | 2.03 | 1.5168 / 64.2 | element 1 |
| 2 | 3.19 | 3.16 | air |  |
| 3 | -3.42 | 2.73 | 1.58362 / 30.2 | element 2, asphere |
| 4 | -2.55 | 0.67 | air | asphere |
| 5 | 13.99 | 3.21 | 1.50869 / 56 | element 3, asphere |
| 6 | -4.21 | 4.422521 | air | asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -3.75 | -1.02E-02 | -3.98E-04 | -8.13E-03 | 3.64E-03 | 4.77E-04 | -3.38E-04 | -4.03E-07 | 8.68E-06 | 5.03E-07 | 3.65E-07 | 2.06E-07 | 9.46E-08 | 3.01E-08 | -2.34E-10 | -1.12E-08 | -1.27E-08 |
| 4 | -0.7 | 2.44E-02 | 4.31E-03 | -3.4E-03 | 3.15E-03 | -8.82E-04 | 2.71E-04 | -2.29E-05 | -1.81E-05 | -9.14E-06 | -3.65E-06 | -1.07E-06 | -7.24E-08 | 2.12E-07 | 2.02E-07 | 1.17E-07 | 4.26E-08 |
| 5 | -36.2 | 3.82E-02 | -6.31E-03 | 1.7E-03 | 1.41E-03 | 2.03E-03 | 1.67E-04 | -3.28E-04 | -5.13E-04 | 4.36E-06 | -1.8E-06 | -4.36E-06 | -4.07E-06 | -2.06E-06 | 5.06E-07 | 2.21E-06 | 2.58E-06 |
| 6 | -3.78 | -8.98E-03 | 1.43E-02 | -8.63E-03 | 3.51E-03 | -2.52E-04 | 1.13E-05 | -6.55E-06 | 9.52E-07 | -1.28E-06 | -6.1E-07 | -2.66E-07 | -8.04E-08 | -6.35E-09 | 1.81E-08 | 2.13E-08 | 1.79E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0236 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 6, 7.
