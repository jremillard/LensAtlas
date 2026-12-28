# Wide-angle lens, 15 elements, 19.175 mm, f/1.88

- lens: US12326546B2/example-3
- source: US12326546B2
- example: Example 3, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.175
- f_number: 1.88
- half_field_deg: 48.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 15 elements and 6 aspheric
surfaces. The focal length is 19.175 mm at f/1.88, with a half field of 48.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.445 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.5762 | 5.5887 | 1.58144 / 40.9 | element 1 |
| 2 | 91.8932 | 2.4026 | air |  |
| 3 | 46.1343 | 1 | 1.90366 / 31.3 | element 2 |
| 4 | 14.1042 | 6.1725 | air |  |
| 5 | 31.8966 | 1 | 1.59282 / 68.6 | element 3 |
| 6 | 17.2625 | 4.2981 | air |  |
| 7 | 101.3949 | 1 | 1.437 / 95.1 | element 4 |
| 8 | 31.1098 | 3.3094 | air |  |
| 9 | 527.3998 | 7.0133 | 2.001 / 29.1 | element 5 |
| 10 | -34.5941 | 2.8105 | air |  |
| 11 | -11.2032 | 2.2154 | 1.58699 / 59.5 | element 6, asphere |
| 12 | -16.0138 | 4.5811 | air | asphere |
| 13 | infinity | 2.6 | air | stop |
| 14 | 50.3914 | 6.1981 | 1.59282 / 68.6 | element 7 |
| 15 | -34.7047 | 0.5 | air |  |
| 16 | 137.4474 | 2.07 | 1.64769 / 33.8 | element 8 |
| 17 | 6883.03 | 0.5 | air |  |
| 18 | 69.5589 | 1 | 1.91082 / 35.2 | element 9 |
| 19 | 15.1655 | 0.01 | 1.56732 / 42.8 | element 10 |
| 20 | 15.1655 | 7.776 | 1.55032 / 75.5 | element 11 |
| 21 | -89.3985 | 2.1371 | air |  |
| 22 | 236.8208 | 5.2027 | 1.58699 / 59.5 | element 12, asphere |
| 23 | -32.7172 | 1.8736 | air | asphere |
| 24 | -37.5456 | 3.0399 | 1.58699 / 59.5 | element 13, asphere |
| 25 | 461.5252 | 7.0167 | air | asphere |
| 26 | 68.7517 | 8.1187 | 1.59349 / 67 | element 14 |
| 27 | -28.8313 | 0.3711 | air |  |
| 28 | -56.1936 | 1.3944 | 1.84666 / 23.8 | element 15 |
| 29 | 120.6854 | 18.786627 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.879475 | 2.49983E-04 | -9.14352E-07 | 2.48418E-09 | 0 |
| 12 | 0.11016 | 2.4166E-04 | -5.00473E-07 | 7.68041E-10 | 4.63103E-12 |
| 22 | 0 | 1.93299E-05 | -1.37964E-07 | 4.59455E-10 | 3.25229E-13 |
| 23 | 0 | 2.70521E-05 | -2.54348E-07 | 1.17625E-09 | -2.40687E-12 |
| 24 | 0.267092 | 1.51171E-04 | -6.95355E-07 | 2.31329E-09 | -4.60797E-12 |
| 25 | 1 | 1.52464E-04 | -3.66743E-07 | 3.63255E-10 | -6.45997E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.1747 | mm | 0.0767 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.8 | mm | 0.0752 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.445 deg | 19.494 | mm | 0.39 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
