# Zoom projection lens, 11 elements, 16.11 to 19.33 mm, f/1.58 to 1.67

- lens: US7706079B2/example-3
- source: US7706079B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 16.11 to 19.33
- f_number: 1.58 to 1.67
- half_field_deg: 37 to 31.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 3 aspheric surfaces. The focal length is 16.11 to 19.33 mm at f/1.58 to 1.67,
with a half field of 37 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.11 | 1.58 | 37 | 10.34 | 9.63 | 17.66 | 0.58 | -0.1844422 |
| 2 | 19.33 | 1.67 | 31.6 | 8.56 | 0.84 | 21.92 | 6.89 | -0.2674941 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.312 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 22.846 | 0.14 | 1.52771 / 41.8 | thin plastic layer |
| 3 | 19.609 | 10.62 | air | asphere |
| 4 | -153.476 | 1.6 | 1.6516 / 58.4 | element 2 |
| 5 | 39.032 | d5 | air |  |
| 6 | infinity | 2.84 | 1.84666 / 23.8 | element 3 |
| 7 | -112.135 | 0.2 | air |  |
| 8 | 42.317 | 3.82 | 1.8061 / 40.9 | element 4 |
| 9 | 143.308 | d9 | air |  |
| 10 | 51.027 | 5.03 | 1.7725 / 49.6 | element 5 |
| 11 | -67.851 | 1.3 | 1.84666 / 23.8 | element 6 |
| 12 | -174.088 | d12 | air |  |
| 13 | -35.023 | 1.5 | 1.80348 / 40.4 | element 7, asphere |
| 14 | -93.034 | 3.41 | air | asphere |
| 15 | -19.613 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | 76.956 | 5.43 | 1.60311 / 60.6 | element 9 |
| 17 | -26.981 | 0.2 | air |  |
| 18 | -345.384 | 7.43 | 1.6516 / 58.4 | element 10 |
| 19 | -21.847 | d19 | air |  |
| 20 | 58.873 | 5.72 | 1.72 / 43.7 | element 11 |
| 21 | -93.957 | 7.4 | air |  |
| 22 | infinity | 29.5 | 1.5168 / 64.2 | glass block or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.0483666E-04 | -3.5528325E-05 | 2.2543538E-06 | -9.459615E-08 | -3.2670138E-09 | 9.3746653E-11 | 9.9055951E-12 | 1.4982866E-13 | -2.001043E-14 | -2.0892666E-15 | -7.8329282E-17 | 5.143097E-18 | 7.7317898E-19 | -3.5639788E-20 |
| 13 | 0 | -5.359958E-06 | 2.0243816E-04 | -4.2174867E-06 | -8.9207677E-07 | -5.4129309E-08 | 1.3515933E-10 | 1.959032E-10 | 3.9350556E-11 | 3.5025992E-12 | 3.5647273E-14 | -3.5937288E-14 | -6.3457578E-15 | -3.9792834E-16 | 9.2239928E-17 |
| 14 | 0 | 0 | 2.1986913E-04 | 0 | -1.2950452E-06 | -2.8902678E-08 | 1.8075289E-09 | 2.6340159E-10 | 1.4587862E-11 | 8.0499326E-14 | -1.2339364E-13 | -1.2906191E-14 | -6.0736038E-16 | 4.2881279E-17 | 1.3436385E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.11 | mm | 0.0644 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 19.33 | mm | 0.0773 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a back focus of 26.82 mm at the wide end, in air. It agrees with an object about
  1.4 m away; at that distance the image is at the last surface.
- K is 0 for a sphere, as in the usual formula.
- Thickness d5 at the wide end: the patent prints 10.04, used is 10.34. The sum of the moving spaces
  is then the same at both ends (38.21), and the image stays in place.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
