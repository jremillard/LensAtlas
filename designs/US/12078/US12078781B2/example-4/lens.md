# Camera lens, 9 elements, 30.58 mm, f/3.5

- lens: US12078781B2/example-4
- source: US12078781B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.58
- f_number: 3.5
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 30.58 mm at f/3.5, with a half field of 23.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.9093 | 1.51 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 15 | 4.44 | air | asphere |
| 3 | 24.3469 | 2.77 | 1.89286 / 20.36 | element 2 |
| 4 | -37.9748 | 3.17 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13 | 1.85 | 1.95375 / 32.32 | element 3 |
| 7 | -17.0777 | 0.5 | air |  |
| 8 | 94.5698 | 1 | 2.1042 / 17.02 | element 4 |
| 9 | 17.6079 | 7.41 | 1.497 / 81.54 | element 5 |
| 10 | -22.6664 | 0.1 | air |  |
| 11 | 40.9761 | 4.46 | 1.72903 / 54.04 | element 6, asphere |
| 12 | -18.9513 | 1.5 | air | asphere |
| 13 | 42.7802 | 0.7 | 2.001 / 29.13 | element 7 |
| 14 | 15.6323 | 13 | air |  |
| 15 | 53.9943 | 4.3 | 1.98613 / 16.48 | element 8 |
| 16 | -37.4688 | 1.11 | 1.6398 / 34.47 | element 9 |
| 17 | 24.4565 | 20.12 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.007523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.9513673E-04 | -1.4336499E-05 | 3.0349421E-07 | -3.208904E-09 | -2.4883589E-11 | 1.0388309E-12 | -7.9051067E-15 |
| 2 | 0 | 5.1070948E-04 | -1.1154994E-05 | 1.0643003E-07 | 1.7580614E-09 | -5.715946E-11 | 9.2715306E-14 | 5.7177817E-15 |
| 11 | 0 | -5.0278071E-05 | 2.0210526E-07 | -1.0746625E-08 | -7.1777986E-11 | 1.4612941E-12 | 4.3964308E-15 | -4.2641527E-16 |
| 12 | 0 | -4.7735075E-06 | 8.9720488E-08 | -9.457855E-09 | -9.7421867E-12 | 4.3408532E-13 | 3.3658735E-16 | -1.6719442E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.58 | mm | 0.122 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
