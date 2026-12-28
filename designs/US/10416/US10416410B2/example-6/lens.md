# Camera lens, 10 elements, 32.825 mm, f/2.21

- lens: US10416410B2/example-6
- source: US10416410B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.825
- f_number: 2.21
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 32.825 mm at f/2.21, with a half field of
23.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.09298 | 1.2 | 1.72916 / 54.68 | element 1 |
| 2 | 16.66039 | 3 | air |  |
| 3 | 58.53799 | 1.8 | 1.95906 / 17.47 | element 2 |
| 4 | 98.28598 | 1 | air |  |
| 5 | 15.3037 | 5.584 | 1.59522 / 67.73 | element 3 |
| 6 | -181.08854 | 5 | air |  |
| 7 | infinity | 4.613 | air | stop |
| 8 | -31.7208 | 1.6 | 1.68893 / 31.08 | element 4, asphere |
| 9 | 47.93037 | 0.7 | air | asphere |
| 10 | -206.84263 | 3.01 | 1.816 / 46.62 | element 5 |
| 11 | -12.50828 | 1.21 | 1.69895 / 30.13 | element 6 |
| 12 | 25.94581 | 4.25 | 1.883 / 40.76 | element 7 |
| 13 | -15.41909 | 2.664 | air |  |
| 14 | -19.33345 | 1.9 | 1.854 / 40.38 | element 8, asphere |
| 15 | -38.88273 | 5.359 | air | asphere |
| 16 | -24.14504 | 1.26 | 1.62041 / 60.29 | element 9 |
| 17 | infinity | 3.421 | 2.00069 / 25.46 | element 10 |
| 18 | -54.22504 | 13.198 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 2.0144128E-05 | -1.5551729E-04 | 1.4996655E-05 | -2.6401283E-06 | -1.7482991E-07 | 1.2601894E-08 | 2.0371868E-09 |
| 9 | 0 | 5.7979654E-05 | 4.4444943E-05 | -1.8947844E-06 | 9.4758382E-07 | -6.3038027E-08 | -1.4763895E-09 | -2.0953789E-09 |
| 14 | 0 | 3.6599063E-05 | -1.3561229E-05 | 1.5507403E-04 | -6.7050662E-05 | 2.3363662E-05 | -4.2760146E-06 | -5.4177365E-07 |
| 15 | 0 | 1.1433402E-04 | -2.7443178E-04 | 2.3853446E-04 | -2.0553213E-05 | -1.841044E-05 | 5.2693723E-06 | 4.5536827E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 2.6285092E-10 | -1.6182848E-11 | -7.2590626E-12 | -7.7929735E-13 | -3.6099796E-14 | 4.9828951E-15 | 1.8226043E-15 |
| 9 | 1.1455002E-10 | -1.9532978E-11 | 3.2944397E-12 | 3.9502238E-13 | 2.7405249E-14 | 1.7449243E-15 | -1.3255013E-15 |
| 14 | 3.7955889E-07 | -3.7110368E-08 | -8.3799837E-09 | 1.7678112E-09 | 3.7189363E-11 | -2.988818E-11 | 1.0082214E-12 |
| 15 | -2.0246538E-07 | 2.0125925E-08 | 2.7029379E-09 | -5.2903246E-10 | -4.4592137E-12 | 5.4435737E-12 | -1.9121986E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 2.3960876E-16 | 3.1436736E-17 | -6.5594774E-19 | -1.0318799E-18 |
| 9 | 8.3248653E-18 | -1.8410642E-17 | 2.0613372E-18 | 3.1503643E-22 |
| 14 | 2.2513405E-13 | -1.348219E-14 | -6.2514994E-16 | 4.6986309E-17 |
| 15 | -2.2456072E-14 | 1.3983374E-15 | 1.9713215E-17 | -2.3078668E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.825 | mm | 0.131 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
