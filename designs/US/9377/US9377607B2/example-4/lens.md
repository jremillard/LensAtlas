# Wide-angle lens, 13 elements, 10.31 mm, f/4.12

- lens: US9377607B2/example-4
- source: US9377607B2
- example: Example 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.31
- f_number: 4.12
- half_field_deg: 54.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
13 elements and 6 aspheric surfaces. The focal length is 10.31 mm at f/4.12, with a half field of
54.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.9966 | 1.6998 | 1.754999 / 52.32 | element 1 |
| 2 | 13.3598 | 2.4998 | air |  |
| 3 | 18.5184 | 1.4999 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 9.3336 | 7.7314 | air | asphere |
| 5 | -48.8351 | 1.3 | 1.592824 / 68.63 | element 3 |
| 6 | 37.3049 | 0.3426 | air |  |
| 7 | 25.9395 | 3.8767 | 1.882997 / 40.76 | element 4 |
| 8 | -90.4402 | 18.33 | air |  |
| 9 | infinity | 1.3 | air | stop |
| 10 | 16.6667 | 0.8102 | 1.834 / 37.16 | element 5 |
| 11 | 8.4279 | 4.0002 | 1.595509 / 39.24 | element 6 |
| 12 | 118.8185 | 5.84 | air |  |
| 13 | 35.7161 | 0.71 | 1.804 / 46.58 | element 7 |
| 14 | 9.1398 | 3.5002 | 1.618 / 63.33 | element 8 |
| 15 | 97.6626 | 2.47 | air |  |
| 16 | 24.6962 | 5.5528 | 1.497103 / 81.56 | element 9, asphere |
| 17 | -15.3075 | 1.2998 | air | asphere |
| 18 | 49.8831 | 0.9098 | 1.816 / 46.62 | element 10 |
| 19 | 12.3856 | 7.8526 | 1.496999 / 81.54 | element 11 |
| 20 | -13.3928 | 0.1998 | air |  |
| 21 | -12.5 | 0.9998 | 1.696799 / 55.46 | element 12, asphere |
| 22 | -499.9123 | 2 | air | asphere |
| 23 | -79.7491 | 3.4998 | 1.696797 / 55.53 | element 13 |
| 24 | -39.3959 | 5 | air |  |
| 25 | infinity | 2.85 | 1.516798 / 64.2 |  |
| 26 | infinity | 8.1488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.3817779E-19 | 4.4410157E-04 | -6.1920288E-05 | 9.2176527E-07 | 3.4039567E-07 | -1.9428313E-08 | -7.6823472E-10 |
| 4 | -1.44666424 | 3.7470548E-19 | 6.1959628E-04 | -6.9016759E-05 | -1.0157498E-06 | 6.3342403E-07 | -2.9377138E-08 | -2.83024E-09 |
| 16 | 0 | 1.4985194E-19 | -6.7428391E-05 | -9.218898E-06 | -1.7400671E-06 | 7.6282519E-07 | -3.2464143E-08 | -1.0820187E-08 |
| 17 | 0 | 0 | -1.006567E-04 | -1.5716077E-05 | 3.9221834E-06 | -2.9164884E-07 | -9.5812239E-09 | 5.8031148E-09 |
| 21 | 0 | 0 | -4.6486987E-04 | 8.4542128E-05 | 4.3816463E-06 | -9.7804657E-07 | -4.7988906E-08 | 5.9074552E-09 |
| 22 | 0 | 0 | -3.5481301E-04 | 8.6762538E-05 | 2.6510699E-06 | -1.2095651E-06 | 3.2456981E-09 | 7.3230369E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | 7.5852151E-11 | 7.8722766E-13 | -1.1850724E-13 |
| 4 | 2.5958657E-10 | 3.5359267E-12 | -6.2174234E-13 |
| 16 | 7.450068E-10 | 4.5312369E-11 | -2.9810237E-12 |
| 17 | -5.805462E-10 | -2.6351579E-11 | 4.0629559E-12 |
| 21 | 4.2567871E-10 | -1.3137637E-11 | -1.3261204E-12 |
| 22 | -6.7832519E-11 | -1.6363737E-11 | 5.6302149E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.31 | mm | 0.0412 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
