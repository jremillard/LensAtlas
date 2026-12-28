# Camera lens, 11 elements, 23.74 mm, f/1.45

- lens: US9329362B2/example-4
- source: US9329362B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.74
- f_number: 1.45
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 23.74 mm at f/1.45, with a half field of
30.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.198 | 1.42 | 1.48749 / 70.2 | element 1 |
| 2 | 39.135 | 4 | air |  |
| 3 | 181.44 | 1.3 | 1.61293 / 37 | element 2 |
| 4 | 27.399 | 11.93 | air |  |
| 5 | 36.435 | 4.08 | 2.00069 / 25.5 | element 3 |
| 6 | -1126.3 | 1.94 | air |  |
| 7 | 22.894 | 5.15 | 1.883 / 40.8 | element 4 |
| 8 | -76.171 | 3.5 | 1.8081 / 22.8 | element 5 |
| 9 | 13.753 | 0.25 | air |  |
| 10 | 14.851 | 2.06 | 1.713 / 53.9 | element 6 |
| 11 | 23.69 | 2.65 | air |  |
| 12 | infinity | 7.13 | air | stop |
| 13 | -8.922 | 1.27 | 1.80348 / 40.4 | element 7, asphere |
| 14 | -11.386 | 0.15 | air | asphere |
| 15 | 155.26 | 5.81 | 1.883 / 40.8 | element 8 |
| 16 | -13.316 | 1.21 | 1.68893 / 31.1 | element 9 |
| 17 | 59.524 | 5.56 | 1.883 / 40.8 | element 10 |
| 18 | -25.586 | 0.9 | air |  |
| 19 | -91.051 | 1.2 | 1.8081 / 22.8 | element 11 |
| 20 | 249.64 | 10 | air |  |
| 21 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.75763 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -0.9 | 1.6085859E-04 | 3.1604165E-04 | 1.3528598E-04 | -1.9524496E-04 | 8.499003E-05 | -5.8469037E-06 | -5.8141716E-06 |
| 14 | -0.9 | -3.8031887E-05 | 9.1351152E-04 | -6.7979931E-04 | 4.1157887E-04 | -1.4922693E-04 | 2.714366E-05 | 1.5049108E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | 1.2818564E-06 | 1.8591384E-07 | -8.3124906E-08 | 2.8662325E-10 | 2.7277112E-09 | -2.2027007E-10 | -4.1473274E-11 |
| 14 | -1.9425352E-06 | 3.5630785E-07 | 4.2682107E-09 | -1.0368272E-08 | 1.1746916E-09 | 5.4804383E-11 | -2.063555E-11 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | 6.4318314E-12 | 6.6823865E-14 | -5.4568937E-14 | 2.5445767E-15 |
| 14 | 1.1008282E-12 | 7.1694592E-14 | -9.6542271E-15 | 2.8985477E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.74 | mm | 0.095 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
