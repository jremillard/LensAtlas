# Miniature camera lens, 4 elements, 3.166 mm

- lens: US8908082B2/table-4
- source: US8908082B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.166
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging device and mobile
information terminal". It has 4 elements and 8 aspheric surfaces. The focal length is 3.166 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image: surface 9, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.018 | 0.336 | 1.536228 / 53.84 | element 1, asphere |
| 2 | 5.965 | 0.01 | air | asphere |
| 3 | -2.188 | 0.3 | 1.639891 / 23.63 | element 2, asphere |
| 4 | -69.423 | 0.08 | air | asphere |
| 5 | 1.737 | 0.45 | 1.536228 / 53.84 | element 3, asphere |
| 6 | 46.504 | 0.974 | air | asphere |
| 7 | -1.260 | 0.3 | 1.536228 / 53.84 | element 4, asphere |
| 8 | 5.888 | 0.638186 | air | asphere |
| 9 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -10.2724816 | -1.2738727E-01 | 1.8639758E+00 | -2.0491175E+00 | -6.3643957E+00 | 1.7666027E+01 | -3.0776734E+00 | -3.7425345E+01 | 3.1097906E+01 |
| 2 | -1 | -7.9048807E-02 | 3.548392E-01 | -5.028853E+00 | 1.8689251E+01 | -3.820475E+01 | 2.8385532E+01 | 1.6427506E+01 | -2.5175458E+01 |
| 3 | -1 | 5.7649121E-02 | -8.7865599E-01 | 4.9040501E+00 | -1.1430925E+01 | 7.2320134E+00 | 3.8045783E+01 | -9.0152981E+01 | 6.2365363E+01 |
| 4 | -1 | -1.5797904E-02 | -5.1352045E-01 | 2.0820733E+00 | -2.8434707E+00 | 8.4194806E+00 | -4.6913596E+00 | -1.6371357E+01 | 1.7503857E+01 |
| 5 | -11.000009 | -1.1422975E-01 | 4.4595608E-01 | -4.2940008E+00 | 1.441747E+01 | -1.504241E+01 | -7.2167769E+00 | 2.4602204E+01 | -1.3482195E+01 |
| 6 | -4.9171073 | -4.536337E-02 | -4.4560949E-02 | 7.435967E-01 | -2.4741448E+00 | 3.0220403E+00 | -1.6301019E-01 | -1.078105E+00 | 2.1930205E-02 |
| 7 | 0 | 2.4416641E+00 | -1.2557948E+01 | 2.7065242E+01 | -3.2291753E+01 | 2.2328068E+01 | -1.2357241E+01 | 6.7483387E+00 | -1.7751829E+00 |
| 8 | -7.867877 | 1.3744549E+00 | -5.4070313E+00 | 7.3919687E+00 | -4.2480912E+00 | -1.9600168E-02 | 7.5477518E-01 | 4.8460586E-02 | -1.1886476E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.166 | mm | 0.0127 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.2 for the last distance. There the rays do not meet: they come together 0.6382
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 2, 3, 5, 6, 7, 8,
  9, 10.
