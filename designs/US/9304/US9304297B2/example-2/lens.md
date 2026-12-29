# Miniature camera lens, 6 elements, 2.9 mm

- lens: US9304297B2/example-2
- source: US9304297B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.85
- half_field_deg: 48.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is 2.9
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.51081 | 0.433 | 1.527 / 64.1 | element 1, asphere |
| 2 | -3.47675 | 0 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 2.62653 | 1.012 | 1.5325 / 56.1 | element 2, asphere |
| 5 | -0.9559 | 0.07 | air | asphere |
| 6 | -1.34751 | 0.3 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -8.24678 | 0.661 | air | asphere |
| 8 | -0.75542 | 0.5 | 1.521 / 45.1 | element 4, asphere |
| 9 | -0.9116 | 0.081 | air | asphere |
| 10 | 3.15731 | 0.679 | 1.528 / 63.1 | element 5, asphere |
| 11 | -5.61402 | 0.07 | air | asphere |
| 12 | 5.73908 | 0.34 | 1.528 / 50.5 | element 6, asphere |
| 13 | 1.36932 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.58887618 | 4.7014913E-03 | 4.3153179E-04 | -2.6328977E-03 | -4.7669441E-03 | -5.4473718E-03 | 2.297889E-03 | 2.8579548E-02 |
| 2 | -1.70001476 | 3.7626887E-04 | 3.4221039E-04 | 4.4219566E-05 | -1.8256246E-02 | -9.5689235E-02 | 2.7002979E-02 | 2.4619793E-01 |
| 4 | -24.1994 | -1.4494915E-02 | 2.6204798E-01 | -5.116247E-01 | 4.3331547E-01 | -1.2312068E-01 | -4.6802979E-01 | 6.4402813E-01 |
| 5 | -0.36469101 | 2.1764267E-01 | -3.1970085E-02 | 1.2367784E-01 | -2.2800906E-01 | -1.0588412E-01 | 5.3823807E-02 | -1.1641464E-01 |
| 6 | -4.3671476 | 2.2253422E-01 | -2.1650125E-01 | 8.662661E-02 | -3.2519174E-01 | -1.4362916E-01 | 2.5858401E-01 | -2.56882E-02 |
| 7 | -7.1063757 | 4.3804073E-02 | -8.1409019E-02 | 4.3057062E-01 | -9.947995E-01 | 8.6636354E-01 | -2.4464583E-01 | -2.6425944E-02 |
| 8 | -1.10437635 | -2.7054525E-01 | 1.14287E+00 | -3.1255569E+00 | 5.0971374E+00 | -4.2058112E+00 | 1.2419905E+00 | 4.5806551E-01 |
| 9 | -1.11684864 | -2.2239094E-01 | 7.8610644E-01 | -1.7732885E+00 | 1.9865227E+00 | -9.7869299E-01 | -6.9958089E-02 | 2.702228E-01 |
| 10 | -1.15600874 | -2.5056398E-02 | -4.4211782E-02 | -7.1740627E-03 | -7.4459186E-04 | 5.845719E-04 | 5.3270697E-04 | 2.5352447E-05 |
| 11 | -0.31629997 | -4.559694E-02 | 2.9973211E-02 | -2.387518E-03 | -2.2854919E-03 | -1.023201E-03 | -3.6556607E-04 | 2.4483047E-05 |
| 12 | -6.3965188 | 8.6178343E-02 | -5.3602529E-01 | 4.7530748E-01 | -1.3906127E-01 | -4.0965396E-02 | 4.2408864E-02 | -1.1329835E-02 |
| 13 | -8.05167 | 1.0927723E-01 | -2.3684926E-01 | 1.1897528E-01 | 2.9845832E-02 | -6.0299162E-02 | 2.7536067E-02 | -5.6116826E-03 |

| surface | A10 |
|---|---|
| 1 | -9.2603722E-03 |
| 2 | -2.1947013E-02 |
| 4 | -3.2072404E-01 |
| 5 | 2.746589E-01 |
| 6 | 1.1043061E-01 |
| 7 | 5.6158128E-03 |
| 8 | -2.8852478E-01 |
| 9 | -6.3518107E-02 |
| 10 | -7.8948458E-04 |
| 11 | 2.2364641E-04 |
| 12 | 1.0244273E-03 |
| 13 | 4.2955214E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.96 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
