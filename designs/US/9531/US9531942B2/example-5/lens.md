# Camera lens, 10 elements, 56.75 mm, f/1.25

- lens: US9531942B2/example-5
- source: US9531942B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.75
- f_number: 1.25
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 2 aspheric surfaces. The focal length is 56.75 mm at f/1.25, with a half field of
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
| 1 | 56.98 | 2.61 | 1.6968 / 55.5 | element 1 |
| 2 | 73.81 | 0.15 | air |  |
| 3 | 45.04 | 6.47 | 1.497 / 81.6 | element 2 |
| 4 | 282.62 | 0.15 | air |  |
| 5 | 36.67 | 3.4 | 1.497 / 81.6 | element 3 |
| 6 | 50.74 | 0.15 | air |  |
| 7 | 29.69 | 12.77 | 1.91082 / 35.3 | element 4 |
| 8 | 39.26 | 0.72 | air |  |
| 9 | 51.65 | 1.2 | 1.84666 / 23.8 | element 5 |
| 10 | 15.69 | 6.04 | air |  |
| 11 | infinity | 9.88 | air | stop |
| 12 | -91.92 | 2.9 | 1.8061 / 40.9 | element 6, asphere |
| 13 | 175.11 | 0.23 | air | asphere |
| 14 | infinity | 5.87 | 1.95375 / 32.3 | element 7 |
| 15 | -16.21 | 1.17 | 1.78472 / 25.7 | element 8 |
| 16 | 31.46 | 5.87 | 1.95375 / 32.3 | element 9 |
| 17 | -61.23 | 0.86 | air |  |
| 18 | 128.91 | 2.12 | 2.00069 / 25.5 | element 10 |
| 19 | -1721.89 | 10 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 4.211912 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | -1 | -1.859695E-05 | -7.5650825E-05 | -1.1457091E-06 | 1.8461225E-07 | 4.2023954E-09 | -3.1989217E-10 | -2.4861296E-11 |
| 13 | -1 | 1.064242E-05 | -7.7574207E-05 | 2.2802053E-06 | -2.750644E-09 | -5.5285163E-10 | 2.4912432E-10 | 1.7566501E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 12 | -5.1551585E-13 | 4.1625728E-14 | 5.0490699E-15 | 2.9587829E-16 | 8.7354972E-18 | -3.6961409E-19 | -8.6732385E-20 |
| 13 | 2.0782484E-13 | -5.5321508E-14 | -6.0875835E-15 | -3.914564E-16 | -1.7185854E-17 | -3.0716655E-19 | 3.5674115E-20 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 12 | -9.2383532E-21 | -7.8667423E-22 | -5.986492E-23 | -4.2577717E-24 |
| 13 | 5.5220855E-21 | 5.2065229E-22 | 4.1012233E-23 | 2.9313767E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.75 | mm | 0.227 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.06 | mm | 0.0642 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
