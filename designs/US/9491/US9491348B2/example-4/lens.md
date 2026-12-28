# Camera lens, 9 elements, 53.398 mm, f/1.86

- lens: US9491348B2/example-4
- source: US9491348B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.398
- f_number: 1.86
- half_field_deg: 22.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 53.398 mm at f/1.86, with a half field of
22.33 degrees.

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
- Half field: 22.3275 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.469 | 2.26 | 1.592703 / 35.4 | element 1 |
| 2 | 30.379 | 7.77 | 1.72916 / 54.7 | element 2 |
| 3 | -88.171 | 0.1 | air |  |
| 4 | 52.935 | 2.86 | 1.622625 / 58.2 | element 3, asphere |
| 5 | 24.18 | 8.79 | 1.713 / 53.9 | element 4 |
| 6 | -68.484 | 1.71 | air |  |
| 7 | infinity | 2.49 | air | stop |
| 8 | 113.936 | 1 | 1.496997 / 81.6 | element 5 |
| 9 | 21.897 | 14.07 | air |  |
| 10 | 33.938 | 8.97 | 1.8042 / 46.5 | element 6 |
| 11 | -27.291 | 3.11 | 1.56732 / 42.8 | element 7 |
| 12 | 31.535 | 5.86 | air |  |
| 13 | 341.46 | 8 | 1.497103 / 81.6 | element 8, asphere |
| 14 | -18.19 | 1 | 1.806099 / 33.3 | element 9 |
| 15 | -122.488 | 14 | air |  |
| 16 | infinity | 2 | 1.516798 / 64.2 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -6.88428E-06 | -6.17691E-09 | 8.07853E-12 | -1.97496E-14 |
| 13 | 0 | -5.80852E-06 | 8.21675E-09 | -5.73313E-11 | -2.89049E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.3984 | mm | 0.214 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
