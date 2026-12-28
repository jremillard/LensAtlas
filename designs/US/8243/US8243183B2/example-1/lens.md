# Zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.55 to 4.99

- lens: US8243183B2/example-1
- source: US8243183B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 23.87
- f_number: 3.55 to 4.99
- half_field_deg: 40.01 to 8.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 6 aspheric surfaces. The focal length is 5.07 to 23.87 mm at f/3.55 to 4.99, with a half field
of 40.01 to 8.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.55 | 40.005 | 1.05 | 8.89 | 8.07 | 2.79 | 2.89 |
| 2 | 11.7 | 4.79 | 17.325 | 6.71 | 3.23 | 5.24 | 6.41 | 2.1 |
| 3 | 23.87 | 4.99 | 8.97 | 8.94 | 1 | 0.2 | 11.35 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.036 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 8.285 | 2.8 | air |  |
| 3 | infinity | 8.2 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 19.721 | 2.67 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -11.961 | d6 | air | asphere |
| 7 | -13.348 | 0.48 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 30.127 | 0.26 | air | asphere |
| 9 | 236.009 | 1.43 | 1.92286 / 20.88 | element 4 |
| 10 | -10.916 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 55.545 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 6.859 | 3.1 | 1.51633 / 64.14 | element 6, asphere |
| 14 | -15.973 | 0.1 | air | asphere |
| 15 | 12.088 | 2.8 | 1.497 / 81.54 | element 7 |
| 16 | -7.603 | 0.5 | 1.7859 / 44.2 | element 8 |
| 17 | -12.027 | 0.1 | air |  |
| 18 | 15.613 | 2 | 1.76182 / 26.52 | element 9 |
| 19 | -7.144 | 0.48 | 2.00069 / 25.46 | element 10 |
| 20 | 4.4 | d20 | air |  |
| 21 | -34.162 | 1.64 | 1.51633 / 64.14 | element 11 |
| 22 | -9.256 | d22 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.767 | -7.62972E-05 | -1.45912E-07 | 1.36771E-08 | -7.10334E-10 |
| 6 | -0.001 | 6.47167E-05 | -3.27416E-07 | 3.39234E-08 | -9.15762E-10 |
| 7 | 1.685 | -1.86967E-04 | 1.47855E-05 | 5.35537E-07 | -4.72659E-08 |
| 8 | -26.417 | -3.24933E-04 | 1.05786E-05 | 1.45228E-06 | -9.89021E-08 |
| 13 | -0.124 | -2.47143E-04 | 3.89617E-06 | 6.27059E-07 | 0 |
| 14 | -2.241 | 5.25271E-04 | -3.92304E-07 | 1.1313E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.005 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.63 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.87 | mm | 0.0955 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.73 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 3.71454): printed BF is a nominal value (rounded d spaces);
  paraxial focus differs by a few hundredths.
