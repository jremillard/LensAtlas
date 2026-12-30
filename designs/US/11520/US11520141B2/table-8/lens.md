# Miniature camera lens, 7 elements, 2.8 mm, f/1.2

- lens: US11520141B2/table-8
- source: US11520141B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 1.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Dongguan Yutong Optical Technology Co., Ltd. from the patent "Optical
lens". It has 7 elements and 11 aspheric surfaces. The focal length is 2.8 mm at f/1.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number 1.2 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.03 | 0.68 | 1.59 / 68.6 | element 1 |
| 2 | 2.99 | 0.57 | air |  |
| 3 | 1.95 | 1.02 | 1.54 / 55.7 | element 2, asphere |
| 4 | 1.61 | 2.65 | air | asphere |
| 5 | -3.34 | 1.02 | 1.64 / 23.9 | element 3, asphere |
| 6 | -3.32 | 0.42 | air | asphere |
| 7 | 17.73 | 2.12 | 1.81 / 40.7 | element 4, asphere |
| 8 | -9.61 | 0.42 | air | asphere |
| 9 | 8.45 | 2.12 | 1.54 / 55.7 | element 5, asphere |
| 10 | -6.88 | 0.17 | air | asphere |
| 11 | -11.09 | 0.85 | 1.66 / 20.3 | element 6, asphere |
| 12 | 2.54 | 2.55 | 1.54 / 55.7 | element 7, asphere |
| 13 | -3.57 | 3.001379 | air | asphere |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.88 | -3.92E-03 | -2.85E-04 | -4.04E-04 | 4.53E-06 | 6.16E-06 | -3.61E-07 |
| 4 | -1.04 | -2.85E-03 | -3.5E-03 | -6.28E-04 | 2.12E-04 | -1.26E-05 | 1.06E-07 |
| 5 | -3.84 | -4.33E-03 | 2.91E-03 | 3.61E-04 | -1.38E-04 | 1.48E-05 | -6.74E-07 |
| 6 | -2.2 | 7.46E-03 | 1.35E-03 | 1.94E-04 | 2.23E-05 | -1.28E-05 | 7.19E-07 |
| 7 | 31.37 | 4.87E-03 | -7.9E-05 | 4.36E-05 | -3.8E-06 | -3.55E-07 | 2.58E-08 |
| 8 | 5 | 1.12E-03 | 1.7E-04 | 4.08E-05 | -9.86E-09 | 3.17E-07 | -2.25E-08 |
| 9 | 3.27 | 5.2E-03 | -4.89E-04 | 8.35E-06 | 5.94E-06 | -4.95E-07 | 2.83E-08 |
| 10 | -40.42 | -3.52E-03 | -3.45E-04 | -3.46E-06 | -5.12E-06 | 4.35E-09 | 1.34E-07 |
| 11 | -5 | -6.9E-03 | 2.2E-04 | 1.05E-05 | -1.26E-05 | -1.24E-06 | 2.47E-07 |
| 12 | -10.41 | 5.35E-03 | -2.34E-03 | 9.04E-04 | -9.49E-05 | -7.97E-07 | 2.11E-07 |
| 13 | -6.85 | -8.96E-03 | 1.39E-03 | -9.78E-06 | -1.96E-05 | 1.9E-06 | -1.22E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.0948 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 3.06 for the last distance. There the rays do not meet: they come together 3.0014
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7 the focal length is
  2.794 mm and the rays meet; with the printed ones it is 2.757 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 1.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  8, 9, 10, 11, 12, 13, 14.
