# Camera lens, 11 elements, 56.64 mm, f/1.25

- lens: US9531942B2/example-2
- source: US9531942B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.64
- f_number: 1.25
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 56.64 mm at f/1.25, with a half field of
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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.83 | 2.92 | 1.48749 / 70.2 | element 1 |
| 2 | 283.14 | 0.15 | air |  |
| 3 | 32.69 | 8.96 | 1.497 / 81.6 | element 2 |
| 4 | 185.2 | 0.15 | air |  |
| 5 | 32.05 | 4.63 | 1.497 / 81.6 | element 3 |
| 6 | 58.77 | 0.15 | air |  |
| 7 | 28.79 | 3.62 | 1.883 / 40.8 | element 4 |
| 8 | 44.73 | 1.31 | 1.75211 / 25.1 | element 5 |
| 9 | 28.87 | 2.93 | air |  |
| 10 | 91.92 | 1.3 | 1.673 / 38.2 | element 6 |
| 11 | 16.39 | 6.87 | air |  |
| 12 | infinity | 11.73 | air | stop |
| 13 | -83.99 | 1.5 | 1.58313 / 59.4 | element 7, asphere |
| 14 | 111.2 | 0.39 | air | asphere |
| 15 | -193.97 | 6.56 | 2.001 / 29.1 | element 8 |
| 16 | -14.5 | 1.19 | 1.8081 / 22.8 | element 9 |
| 17 | 30.28 | 6.93 | 2.001 / 29.1 | element 10 |
| 18 | -48.15 | 0.9 | air |  |
| 19 | 293.18 | 1.77 | 1.48749 / 70.2 | element 11 |
| 20 | -293.18 | 10 | air |  |
| 21 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 22 | infinity | 5.500844 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1 | 4.2425135E-04 | -6.3565111E-04 | 1.5141534E-04 | -1.4455559E-05 | -4.3619452E-06 | 1.1549048E-06 | -8.1599752E-09 |
| 14 | -1 | 3.5009218E-04 | -5.129442E-04 | 1.1350612E-04 | -1.0258738E-05 | -3.6767854E-06 | 1.2407439E-06 | -8.9824466E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | -2.0798418E-08 | 1.889692E-09 | -7.7225202E-11 | -3.5276438E-12 | 5.6690626E-12 | -7.1519469E-13 | -3.4765359E-14 |
| 14 | -1.9805153E-08 | 4.6428446E-09 | -2.0450947E-10 | -4.8041079E-11 | 6.9487352E-12 | -5.5601733E-14 | -5.2312392E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | 9.4964095E-15 | -1.8369344E-16 | -3.5656607E-17 | 1.5813241E-18 |
| 14 | 3.3641782E-15 | 6.5265536E-17 | -1.2833826E-17 | 3.4385836E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.64 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.35 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
