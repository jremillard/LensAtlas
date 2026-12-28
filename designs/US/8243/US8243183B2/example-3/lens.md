# Zoom lens, 11 elements, 5.07 to 29.22 mm, f/3.69 to 5.7

- lens: US8243183B2/example-3
- source: US8243183B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 29.22
- f_number: 3.69 to 5.7
- half_field_deg: 40.06 to 7.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 6 aspheric surfaces. The focal length is 5.07 to 29.22 mm at f/3.69 to 5.7, with a half field of
40.06 to 7.36 degrees. The table gives 3 positions.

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
| 1 | 5.07 | 3.69 | 40.065 | 1.06 | 9.51 | 8.54 | 2.79 | 2.72 |
| 2 | 15.3 | 5.6 | 13.435 | 7.65 | 2.92 | 4.67 | 7.29 | 2.1 |
| 3 | 29.22 | 5.7 | 7.36 | 9.54 | 1.03 | 0.2 | 11.66 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.48 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 8.779 | 2.48 | air |  |
| 3 | infinity | 8.2 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.953 | 2.76 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -11.73 | d6 | air | asphere |
| 7 | -14.13 | 0.48 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 26.644 | 0.24 | air | asphere |
| 9 | 178.449 | 1.48 | 1.92286 / 20.88 | element 4 |
| 10 | -10.556 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 34.173 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 6.305 | 3.1 | 1.51633 / 64.14 | element 6, asphere |
| 14 | -16.369 | 0.1 | air | asphere |
| 15 | 14.446 | 2.9 | 1.497 / 81.54 | element 7 |
| 16 | -6.961 | 0.5 | 1.7859 / 44.2 | element 8 |
| 17 | -12.019 | 0.17 | air |  |
| 18 | 15.752 | 2.2 | 1.76182 / 26.52 | element 9 |
| 19 | -5.348 | 0.48 | 2.00069 / 25.46 | element 10 |
| 20 | 4.4 | d20 | air |  |
| 21 | -23.42 | 1.58 | 1.51633 / 64.14 | element 11 |
| 22 | -8.71 | d22 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.463 | -6.3725E-05 | -1.25277E-06 | 3.52325E-08 | -7.78871E-10 |
| 6 | 0.062 | 1.2094E-04 | -1.4655E-06 | 5.86427E-08 | -9.98852E-10 |
| 7 | 1.583 | -4.03934E-04 | 2.4624E-05 | -9.9129E-08 | -3.24687E-08 |
| 8 | -58 | -3.3573E-04 | 1.53012E-05 | 9.58581E-07 | -9.01726E-08 |
| 13 | 0.632 | -7.21213E-04 | -4.47065E-06 | 5.58784E-07 | -4.21653E-08 |
| 14 | -8.781 | 2.6118E-04 | 1.07343E-05 | 7.54335E-07 | 9E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.065 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.3 | mm | 0.0612 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.63 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 29.22 | mm | 0.117 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.73 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 3.75441): printed BF is a nominal value (rounded d spaces);
  paraxial focus differs by a few hundredths.
