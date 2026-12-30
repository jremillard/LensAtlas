# Wide-angle lens, 3 elements, 2.48 mm, f/2.4

- lens: US7813056B2/table-19
- source: US7813056B2
- example: Table 19, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.48
- f_number: 2.4
- half_field_deg: 54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Imaging lens and camera system including
the same lens". It has 3 elements and 4 aspheric surfaces. The focal length is 2.48 mm at f/2.4,
with a half field of 54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 54 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.77 | 0.46 | 1.5168 / 64.2 | element 1 |
| 2 | 2.01 | 2.63 | air |  |
| 3 | -4.52 | 2 | 1.58362 / 30.2 | element 2, asphere |
| 4 | -2.53 | 0.57 | air | asphere |
| 5 | infinity | 0.11 | air | stop |
| 6 | -233.44 | 1.64 | 1.50869 / 56 | element 3, asphere |
| 7 | -2.74 | 4.418036 | air | asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -3.57 | -9.39E-03 | -7.7E-03 | -8.53E-03 | 3.62E-03 | 4.81E-04 | -3.32E-04 | 4.96E-07 | 8.2E-06 | -1.67E-07 | 4.05E-07 | 1.87E-07 | 8.51E-08 | 3.89E-08 | -9.86E-09 | -8.08E-09 | -4.38E-10 |
| 4 | -0.629 | 7.69E-03 | 7.61E-03 | -4.43E-03 | 2.9E-03 | -9.14E-04 | 2.78E-04 | -1.14E-05 | -8.4E-06 | -2.67E-06 | 2.78E-07 | 1.07E-06 | 9.45E-07 | 5.94E-07 | 2.53E-07 | 1.21E-08 | -1.13E-07 |
| 6 | -29.3 | 1.67E-02 | -7.5E-03 | 1.85E-03 | 1.3E-03 | 1.9E-03 | 6.61E-05 | -3.98E-04 | -5.58E-04 | -2.34E-05 | -1.8E-05 | -1.32E-05 | -8.4E-06 | -3.79E-06 | 2.13E-07 | 2.66E-06 | 3.36E-06 |
| 7 | -3.5 | -1.34E-02 | 4.59E-03 | -1.01E-02 | 3.41E-03 | -2.55E-04 | 9.44E-06 | -7.44E-06 | 7.54E-07 | -1.31E-06 | -6.06E-07 | -2.51E-07 | -8.62E-08 | -1.8E-08 | 6.65E-09 | 1.25E-08 | 1.17E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.48 | mm | 0.03 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- The table gives a focal length of 2.51 mm, 1 percent off the printed 2.48 mm. The picture is sharp
  at the printed image plane, so the table is taken as right and the tolerance is wider here.
