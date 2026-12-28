# Camera lens, 9 elements, 50.911 mm, f/3.6

- lens: US12817152B2/example-3
- source: US12817152B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.911
- f_number: 3.6
- half_field_deg: 27.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 50.911 mm at f/3.6, with a half field of 27.48
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.89571 | 1.01 | 1.80809 / 22.76 | element 1 |
| 2 | 11.53053 | 3.196 | 1.883 / 39.22 | element 2 |
| 3 | 28.06364 | 1.623 | air |  |
| 4 | infinity | 2.282 | air | stop |
| 5 | -218.63323 | 2 | 1.801 / 34.97 | element 3 |
| 6 | 9.72911 | 3.116 | 1.497 / 81.54 | element 4 |
| 7 | -72.45726 | 0.5 | air |  |
| 8 | 32.17903 | 1.84 | 1.95375 / 32.32 | element 5 |
| 9 | -181.86065 | 1.01 | 1.51633 / 64.14 | element 6 |
| 10 | 32.71795 | 10.273 | air |  |
| 11 | -10.88741 | 1.531 | 1.51633 / 64.06 | element 7, asphere |
| 12 | -17.38213 | 2 | air | asphere |
| 13 | -33.34231 | 1.2 | 1.51742 / 52.19 | element 8 |
| 14 | -66.78444 | 0.5 | air |  |
| 15 | -358551.77767 | 4.268 | 2.001 / 29.13 | element 9 |
| 16 | -70.67099 | 13.673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | -1.4272788E-04 | 4.5775275E-05 | -4.2457107E-06 | -1.3675927E-07 | 3.1190028E-08 | 2.6913736E-09 | -6.2367099E-11 |
| 12 | 0 | -9.0347068E-05 | 2.023397E-05 | -1.6463777E-06 | -1.3141754E-08 | 7.2716265E-09 | 3.5481615E-10 | -3.7589068E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 11 | -2.303881E-11 | -2.1218507E-12 | 1.3121289E-13 | 1.4537827E-14 | 9.4327119E-16 | 1.7400649E-17 | 2.7981814E-18 |
| 12 | 4.6851638E-14 | -1.5445871E-13 | -6.4297081E-15 | 7.7763996E-16 | 1.2418402E-16 | 6.1680941E-18 | -2.8410228E-19 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 11 | -7.2125867E-19 | -2.8067262E-19 | 2.3523357E-20 |
| 12 | -6.8967984E-20 | -4.3899327E-21 | 4.7260388E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.911 | mm | 0.204 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.673 | mm | 0.0547 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
