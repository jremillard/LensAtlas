# Zoom lens, 18 elements, 18.595 to 193.923 mm, f/3.61 to 5.77

- lens: US7457049B2/table-16
- source: US7457049B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.595 to 193.923
- f_number: 3.61 to 5.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "High magnification zoom lens". It has 18
elements and 3 aspheric surfaces. The focal length is 18.595 to 193.923 mm at f/3.61 to 5.77. The
table gives 3 positions.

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
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d14 | d21 | d31 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 18.595 | 3.61 | 2.368 | 23.835 | 8.123 | 34.423 | 2.11658 |
| 2 | 60.069 | 5.4 | 30.147 | 10.12 | 2.983 | 60.439 | 2.11604 |
| 3 | 193.923 | 5.77 | 53.678 | 1 | 1.6 | 76.004 | 2.1286 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.321 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 64.506 | 7.42 | 1.49700 / 81.6 | element 2 |
| 3 | -1012.345 | 0.1 | air |  |
| 4 | 57.981 | 5.49 | 1.72916 / 54.7 | element 3 |
| 5 | 170.001 | d5 | air |  |
| 6 | 179.214 | 0.02 | 1.53610 / 41.2 | element 4, asphere |
| 7 | 85.755 | 1 | 1.83500 / 43.0 | element 5 |
| 8 | 13.801 | 6.32 | air |  |
| 9 | -29.987 | 1 | 1.80420 / 46.5 | element 6 |
| 10 | 42.487 | 0.1 | air |  |
| 11 | 31.348 | 4.9 | 1.84666 / 23.8 | element 7 |
| 12 | -31.348 | 2.14 | air |  |
| 13 | -18.793 | 1 | 1.77250 / 49.6 | element 8 |
| 14 | -51.216 | d14 | air |  |
| 15 | infinity | 0.6 | air | stop |
| 16 | 40.097 | 0.2 | 1.53610 / 41.2 | element 9, asphere |
| 17 | 51.832 | 3.32 | 1.43875 / 94.9 | element 10 |
| 18 | -49.648 | 0.1 | air |  |
| 19 | 23.243 | 5.04 | 1.51742 / 52.2 | element 11 |
| 20 | -30.167 | 1 | 1.83400 / 37.3 | element 12 |
| 21 | 56.344 | d21 | air |  |
| 22 | 33.426 | 0.2 | 1.53610 / 41.2 | element 13, asphere |
| 23 | 44.636 | 3.83 | 1.58913 / 61.3 | element 14 |
| 24 | -42.765 | 0.1 | air |  |
| 25 | 68.985 | 3.1 | 1.58144 / 40.9 | element 15 |
| 26 | -90.275 | 1.12 | air |  |
| 27 | -191.78 | 1 | 1.83400 / 37.3 | element 16 |
| 28 | 21.191 | 1.73 | air |  |
| 29 | 135.373 | 4.55 | 1.58144 / 40.9 | element 17 |
| 30 | -19.524 | 1 | 1.76182 / 26.6 | element 18 |
| 31 | -36.336 | d31 | air |  |
| 32 | 4.00 | 1.5168 | air |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 2.12877E-05 | -5.34987E-08 | 2.00628E-10 | -2.84803E-13 |
| 16 | -1 | 2.01794E-06 | -1.40982E-07 | 2.44151E-09 | -1.40006E-11 |
| 22 | -1 | -2.02994E-05 | 6.13913E-08 | -5.64655E-10 | 1.95935E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.595 | mm | 0.0744 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 60.069 | mm | 0.24 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 193.923 | mm | 0.776 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
