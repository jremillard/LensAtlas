# Camera lens, 10 elements, 56.73 mm, f/1.25

- lens: US9531942B2/example-4
- source: US9531942B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.73
- f_number: 1.25
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 2 aspheric surfaces. The focal length is 56.73 mm at f/1.25, with a half field of
14.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.37 | 2.46 | 1.6968 / 55.5 | element 1 |
| 2 | 265.79 | 0.15 | air |  |
| 3 | 38.58 | 6.84 | 1.59282 / 68.6 | element 2 |
| 4 | 151.21 | 0.15 | air |  |
| 5 | 32.44 | 3.48 | 1.497 / 81.6 | element 3 |
| 6 | 42.87 | 0.15 | air |  |
| 7 | 26.34 | 8.63 | 1.497 / 81.6 | element 4 |
| 8 | 55.73 | 0.5 | air |  |
| 9 | 67.07 | 4.06 | 1.6727 / 32.1 | element 5 |
| 10 | 15.01 | 5.76 | air |  |
| 11 | infinity | 9.8 | air | stop |
| 12 | -23.63 | 3.72 | 1.8061 / 40.9 | element 6, asphere |
| 13 | -37.53 | 0.17 | air | asphere |
| 14 | 155.81 | 6.42 | 1.95375 / 32.3 | element 7 |
| 15 | -16.68 | 1.08 | 1.76182 / 26.5 | element 8 |
| 16 | 24.02 | 5.3 | 1.95375 / 32.3 | element 9 |
| 17 | infinity | 0.83 | air |  |
| 18 | 83.25 | 2.14 | 2.00069 / 25.5 | element 10 |
| 19 | 249.6 | 10 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 3.540938 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | -1 | 6.4630286E-06 | 1.0670362E-05 | -2.0763456E-06 | 1.2896918E-07 | 2.6103662E-09 | -3.3670462E-10 | -2.3398034E-11 |
| 13 | -1 | 3.0945225E-05 | 5.9764825E-06 | 1.0955266E-06 | -1.0398627E-07 | -8.4538472E-10 | 3.5832138E-10 | 2.1720451E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 12 | -3.7339644E-13 | 5.0851514E-14 | 5.6050217E-15 | 3.2955709E-16 | 1.0795749E-17 | -2.4467662E-19 | -7.9345536E-20 |
| 13 | 2.3353743E-13 | -5.944428E-14 | -6.2388575E-15 | -3.8333518E-16 | -1.5678501E-17 | -1.7558536E-19 | 4.4642446E-20 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 12 | -8.8158978E-21 | -7.6335102E-22 | -5.8620456E-23 | -4.1934292E-24 |
| 13 | 6.0574364E-21 | 5.5002855E-22 | 4.2532673E-23 | 3.0067592E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.73 | mm | 0.227 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.39 | mm | 0.0616 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
