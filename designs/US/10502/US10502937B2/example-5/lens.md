# Zoom lens, 13 elements, 3.65 to 52.666 mm, f/1.63 to 4.55

- lens: US10502937B2/example-5
- source: US10502937B2
- example: Example 5, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.65 to 52.666
- f_number: 1.63 to 4.55
- half_field_deg: 48.85 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements and 8 aspheric surfaces. The focal length is
3.65 to 52.666 mm at f/1.63 to 4.55, with a half field of 48.85 to 4.05 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.65 | 1.632 | 48.85 | 0.603 | 37.203 | 24.545 | 1.891 | 7.444 | 3.501239 |
| 2 | 12.992 | 2.7 | 16.05 | 21.952 | 15.854 | 10.467 | 6.392 | 17.021 | 3.501674 |
| 3 | 52.666 | 4.55 | 4.05 | 36.81 | 0.996 | 1.276 | 25.644 | 6.96 | 3.498945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.306 | 1.399 | 1.8 / 29.84 | element 1 |
| 2 | 32.031 | 9.078 | 1.497 / 81.54 | element 2 |
| 3 | 851.036 | 0.142 | air |  |
| 4 | 41.945 | 5.484 | 1.883 / 40.76 | element 3 |
| 5 | 447.322 | d5 | air |  |
| 6 | 379.186 | 0.804 | 1.72916 / 54.68 | element 4 |
| 7 | 10.43 | 6.056 | air |  |
| 8 | -47.652 | 0.7 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 13.546 | 2.67 | air | asphere |
| 10 | 41.658 | 3.435 | 2.00069 / 25.46 | element 6 |
| 11 | -59.189 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 16.453 | 3.782 | 1.8061 / 40.88 | element 7, asphere |
| 14 | -327.73 | 3.188 | air | asphere |
| 15 | 29.515 | 0.548 | 2.0033 / 28.27 | element 8 |
| 16 | 9.664 | 7.671 | 1.59282 / 68.63 | element 9 |
| 17 | -35.054 | d17 | air |  |
| 18 | -90.511 | 0.579 | 1.59201 / 67.02 | element 10, asphere |
| 19 | 10.214 | d19 | air | asphere |
| 20 | 10.59 | 5.579 | 1.497 / 81.54 | element 11, asphere |
| 21 | -23.498 | 0.485 | air | asphere |
| 22 | 292.471 | 0.78 | 2.0033 / 28.27 | element 12 |
| 23 | 8.983 | 5.674 | 1.755 / 52.32 | element 13 |
| 24 | -18.709 | 1.124 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 2.1442E-04 | -6.7628E-06 | 7.8379E-08 | -4.3245E-10 | 8.9576E-13 |
| 9 | 0 | 2.1161E-05 | -6.7283E-06 | 8.0061E-08 | -3.6146E-10 | 1.3238E-13 |
| 13 | 0 | -1.9429E-05 | 2.5853E-07 | -3.0991E-09 | 1.5612E-11 | 0 |
| 14 | 0 | 1.8155E-05 | 3.4291E-07 | -4.9516E-09 | 2.7105E-11 | 0 |
| 18 | 0 | 2.6163E-04 | -8.5542E-06 | 9.0393E-08 | 3.4898E-10 | 0 |
| 19 | 0 | 2.2932E-04 | -8.2385E-06 | 1.3535E-09 | 2.2109E-09 | 0 |
| 20 | 0 | -4.4389E-06 | 4.293E-07 | -3.0414E-08 | 4.359E-10 | 0 |
| 21 | 0 | 3.645E-04 | -2.4905E-06 | -9.7499E-10 | 4.6858E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.65 | mm | 0.0146 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.954 | mm | 0.0198 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.85 deg, position 1 | 3.9 | mm | 0.078 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 12.992 | mm | 0.052 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.954 | mm | 0.0198 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 52.666 | mm | 0.211 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.954 | mm | 0.0263 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
