# Camera lens, 14 elements, 56.67 mm, f/1.75

- lens: US12613397B2/example-1
- source: US12613397B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.67
- f_number: 1.75
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 56.67 mm at f/1.75, with a half field of
26.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.7752 | 1.7 | 1.5927 / 35.45 | element 1 |
| 2 | 38.4658 | 1.68 | air |  |
| 3 | 39.4444 | 4.37 | 1.95375 / 32.31 | element 2 |
| 4 | 58.6361 | 15.47 | air |  |
| 5 | 47.1747 | 3.88 | 2.05091 / 26.95 | element 3 |
| 6 | 195.3507 | 2.98 | air |  |
| 7 | 46.9048 | 4.47 | 1.497 / 81.61 | element 4 |
| 8 | -330.299 | 1.22 | 1.7888 / 28.43 | element 5 |
| 9 | 42.5483 | 4.26 | air |  |
| 10 | infinity | 6.65 | air | stop |
| 11 | -67.7803 | 3.88 | 1.7721 / 49.3 | element 6, asphere |
| 12 | -29.6594 | 0.64 | air | asphere |
| 13 | -28.4983 | 1.17 | 1.62589 / 35.71 | element 7 |
| 14 | 23.5438 | 12.44 | 1.59283 / 68.63 | element 8 |
| 15 | -27.7112 | 0.7 | air |  |
| 16 | -28.8287 | 1.23 | 1.7888 / 28.43 | element 9 |
| 17 | 52.3351 | 7.52 | 2.00069 / 25.43 | element 10 |
| 18 | -44.4459 | 3.51 | air |  |
| 19 | 94.8433 | 7.76 | 1.8485 / 43.79 | element 11 |
| 20 | -39.6921 | 1.36 | 1.59551 / 39.22 | element 12 |
| 21 | 58.6314 | 5.06 | air |  |
| 22 | -76.6425 | 1.24 | 1.54072 / 47.23 | element 13 |
| 23 | -750.3849 | 4.11 | air |  |
| 24 | -299.9968 | 3.5 | 1.68863 / 31.2 | element 14, asphere |
| 25 | -593.4954 | 17.4498 | air | asphere |
| 26 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.0582 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | -9.713474E-06 | -1.5209098E-07 | 3.5418863E-09 | -5.5997685E-11 | 5.5503196E-13 | -3.4564182E-15 | 1.3078108E-17 |
| 12 | 0 | -1.9062669E-06 | -1.2250081E-07 | 2.8717554E-09 | -4.4123528E-11 | 4.2981705E-13 | -2.6519418E-15 | 1.0024634E-17 |
| 24 | 0 | -2.3970257E-05 | -9.8719288E-09 | -2.3513245E-11 | 7.9437317E-13 | -6.7634995E-15 | 2.801317E-17 | -5.8875024E-20 |
| 25 | 0 | -1.9100502E-05 | -2.9730877E-08 | 3.1883941E-10 | -1.9712131E-12 | 7.8749013E-15 | -2.0296268E-17 | 3.3821126E-20 |

| surface | A18 | A20 |
|---|---|---|
| 11 | -2.732998E-20 | 2.39775E-23 |
| 12 | -2.113945E-20 | 1.8963057E-23 |
| 24 | 5.6671369E-23 | -1.505705E-26 |
| 25 | -3.3769127E-23 | 1.559849E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.67 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.62 | mm | 0.0825 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
