# Camera lens, 9 elements, 30.85 mm, f/3.51

- lens: US12078781B2/example-1
- source: US12078781B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.85
- f_number: 3.51
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 30.85 mm at f/3.51, with a half field of 23.9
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
| 1 | -49.89 | 1.84 | 1.88202 / 37.22 | element 1, asphere |
| 2 | 15.0845 | 2.75 | air | asphere |
| 3 | 17.5672 | 2.87 | 1.92286 / 18.9 | element 2 |
| 4 | -65.641 | 3.84 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.1524 | 1.44 | 1.9515 / 29.83 | element 3, asphere |
| 7 | -16.3514 | 0.87 | air | asphere |
| 8 | -44.8434 | 1 | 1.95906 / 17.47 | element 4 |
| 9 | 26.2592 | 6.14 | 1.497 / 81.54 | element 5 |
| 10 | -12.4075 | 0.1 | air |  |
| 11 | 523.8062 | 4.63 | 1.7725 / 49.6 | element 6 |
| 12 | -15 | 1.5 | air |  |
| 13 | 35.0371 | 0.7 | 2.001 / 29.13 | element 7 |
| 14 | 15.2214 | 12.24 | air |  |
| 15 | 49.4355 | 5.1 | 2.1042 / 17.02 | element 8 |
| 16 | -20.0772 | 1.11 | 2.0509 / 26.94 | element 9 |
| 17 | 32.4055 | 21.81 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.000497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.8700186E-04 | -1.2524039E-05 | 2.2144266E-07 | -1.6569463E-09 | -2.9686322E-11 | 8.0926214E-13 | -5.4871611E-15 |
| 2 | 0 | 4.956697E-04 | -1.0689265E-05 | 6.2146808E-08 | 2.9213132E-09 | -4.5072031E-11 | -1.1534979E-12 | 2.4153504E-14 |
| 6 | 0 | 3.4285346E-04 | -7.5942044E-07 | -8.4110416E-09 | -2.4656423E-09 | 2.5392972E-11 | 1.3130562E-13 | -5.3654E-16 |
| 7 | 0 | 5.0356942E-04 | 8.3054269E-07 | 1.139332E-08 | -2.1888758E-09 | 1.8267956E-11 | 1.4751413E-13 | -8.6852042E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.85 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
