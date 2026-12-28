# Camera lens, 10 elements, 31.22 mm, f/3.5

- lens: US12078781B2/example-6
- source: US12078781B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.22
- f_number: 3.5
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 31.22 mm at f/3.5, with a half field of
23.6 degrees.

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
- Half field: 23.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.5719 | 1.92 | 1.88202 / 37.22 | element 1, asphere |
| 2 | 15 | 3.29 | air | asphere |
| 3 | 17.1827 | 2.89 | 1.85451 / 25.15 | element 2 |
| 4 | -68.0034 | 3.36 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.4675 | 1.44 | 1.9515 / 29.83 | element 3, asphere |
| 7 | -16.2635 | 1.34 | air | asphere |
| 8 | -35.6978 | 1 | 1.92286 / 20.88 | element 4 |
| 9 | 23.8289 | 5.51 | 1.497 / 81.54 | element 5 |
| 10 | -12.0465 | 0.1 | air |  |
| 11 | 273.9307 | 4.69 | 1.788 / 47.37 | element 6 |
| 12 | -15.0001 | 1.5 | air |  |
| 13 | 74.3499 | 3.04 | 2.1042 / 17.02 | element 7 |
| 14 | -42.6291 | 0.71 | 1.95375 / 32.32 | element 8 |
| 15 | 15 | 13 | air |  |
| 16 | 258.8635 | 4.69 | 1.48749 / 70.24 | element 9 |
| 17 | -18.1519 | 1.1 | 1.816 / 46.62 | element 10 |
| 18 | -62.7756 | 18.39 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | -0.01269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.6653916E-04 | -1.2304628E-05 | 2.2964645E-07 | -2.2792735E-09 | -8.8886102E-12 | 4.0832323E-13 | -2.2479098E-15 |
| 2 | 0 | 4.7809649E-04 | -1.1383025E-05 | 1.0984164E-07 | 1.591598E-09 | -3.6617423E-11 | -1.0568088E-12 | 2.413677E-14 |
| 6 | 0 | 2.7668107E-04 | -3.152645E-07 | -2.3411177E-08 | -2.9892902E-09 | 3.7842314E-11 | 1.8954014E-13 | -1.1887109E-15 |
| 7 | 0 | 4.4873551E-04 | 1.5184738E-06 | -2.5516607E-08 | -1.6845313E-09 | 1.3725476E-11 | 2.8227264E-13 | -1.1082004E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.22 | mm | 0.125 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
