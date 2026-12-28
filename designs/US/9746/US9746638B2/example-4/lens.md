# Camera lens, 14 elements, 1 mm, f/2.4

- lens: US9746638B2/example-4
- source: US9746638B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.4, with a half field of 13.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.64147 | 0.105 | 2.001 / 29.13 | element 1 |
| 2 | 2.14656 | 0.003 | air |  |
| 3 | 0.5388 | 0.042 | 1.43875 / 94.94 | element 2 |
| 4 | 0.26345 | 0.188 | air |  |
| 5 | -0.45741 | 0.033 | 1.72825 / 28.46 | element 3 |
| 6 | 1.03499 | 0.003 | air |  |
| 7 | 1.26223 | 0.075 | 1.741 / 52.64 | element 4 |
| 8 | -0.39336 | 0.052 | air |  |
| 9 | -0.27505 | 0.054 | 1.80809 / 22.76 | element 5 |
| 10 | 2.55358 | 0.003 | air |  |
| 11 | 2.93989 | 0.083 | 1.95375 / 32.32 | element 6 |
| 12 | -0.37976 | 0.003 | air |  |
| 13 | 1.38205 | 0.033 | 1.91082 / 35.25 | element 7 |
| 14 | -21.92271 | 0.003 | air |  |
| 15 | infinity | 0.082 | air | stop |
| 16 | -2.45448 | 0.033 | 1.89286 / 20.36 | element 8 |
| 17 | -0.91952 | 0.033 | 1.881 / 40.14 | element 9 |
| 18 | 0.77675 | 0.018 | air |  |
| 19 | -7.55072 | 0.033 | 1.7432 / 49.29 | element 10, asphere |
| 20 | -2.09387 | 0.635 | air | asphere |
| 21 | 12.19384 | 0.062 | 1.43875 / 94.94 | element 11 |
| 22 | -0.91498 | 0.003 | air |  |
| 23 | 1.66956 | 0.033 | 1.91082 / 35.25 | element 12 |
| 24 | 17.44372 | 0.003 | air |  |
| 25 | 0.76616 | 0.074 | 1.497 / 81.54 | element 13 |
| 26 | -18.26309 | 0.003 | air |  |
| 27 | 0.82191 | 0.033 | 1.57501 / 41.5 | element 14 |
| 28 | 0.45841 | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -812.12496 | 1.0398805E+01 | 7.6793003E+01 | -4.9620868E+02 | 1.5259945E+04 |
| 20 | -56.866557 | 9.4325513E+00 | 1.0577538E+02 | -9.5967492E+02 | 2.5827776E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
