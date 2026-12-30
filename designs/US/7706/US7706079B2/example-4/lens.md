# Zoom projection lens, 11 elements, 16.12 to 19.34 mm, f/1.58 to 1.67

- lens: US7706079B2/example-4
- source: US7706079B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 16.12 to 19.34
- f_number: 1.58 to 1.67
- half_field_deg: 37 to 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 3 aspheric surfaces. The focal length is 16.12 to 19.34 mm at f/1.58 to 1.67,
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
| 1 | 16.12 | 1.58 | 37 | 9.49 | 9.66 | 17.78 | 0.74 | -0.1890562 |
| 2 | 19.34 | 1.67 | 31.7 | 8.01 | 0.79 | 21.88 | 6.98 | -0.272664 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.61 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 21.94 | 0.14 | 1.52771 / 41.8 | thin plastic layer |
| 3 | 18.831 | 11.13 | air | asphere |
| 4 | -105.158 | 1.6 | 1.48749 / 70.4 | element 2 |
| 5 | 37.545 | d5 | air |  |
| 6 | -314.775 | 2.66 | 1.7552 / 27.5 | element 3 |
| 7 | -88.177 | 0.2 | air |  |
| 8 | 39.919 | 3.67 | 1.801 / 35 | element 4 |
| 9 | 107.901 | d9 | air |  |
| 10 | 49.814 | 5.43 | 1.7725 / 49.6 | element 5 |
| 11 | -57.283 | 1.3 | 1.84666 / 23.8 | element 6 |
| 12 | -161.866 | d12 | air |  |
| 13 | -35.023 | 1.5 | 1.80348 / 40.4 | element 7, asphere |
| 14 | -93.034 | 4.02 | air | asphere |
| 15 | -20.491 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | 266.46 | 4.79 | 1.60311 / 60.6 | element 9 |
| 17 | -27.372 | 0.2 | air |  |
| 18 | -184.022 | 7.24 | 1.6516 / 58.4 | element 10 |
| 19 | -21.771 | d19 | air |  |
| 20 | 60.055 | 5.89 | 1.6968 / 55.5 | element 11 |
| 21 | -82.035 | 7.4 | air |  |
| 22 | infinity | 29.5 | 1.5168 / 64.2 | glass block or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.5770555E-05 | -3.298726E-05 | 1.7562559E-06 | -8.1070592E-08 | -3.0735421E-09 | 1.0370446E-10 | 1.0254142E-11 | 9.9327585E-14 | -3.776747E-14 | -3.0126874E-15 | -5.1805087E-17 | 1.118366E-17 | 1.0556827E-18 | -6.299587E-20 |
| 13 | 0 | -5.359958E-06 | 2.0243816E-04 | -4.2174867E-06 | -8.9207677E-07 | -5.4129309E-08 | 1.3515933E-10 | 1.959032E-10 | 3.9350556E-11 | 3.5025992E-12 | 3.5647273E-14 | -3.5937288E-14 | -6.3457578E-15 | -3.9792834E-16 | 9.2239928E-17 |
| 14 | 0 | 0 | 2.1986913E-04 | 0 | -1.2950452E-06 | -2.8902678E-08 | 1.8075289E-09 | 2.6340159E-10 | 1.4587862E-11 | 8.0499326E-14 | -1.2339364E-13 | -1.2906191E-14 | -6.0736038E-16 | 4.2881279E-17 | 1.3436385E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.12 | mm | 0.0645 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 19.34 | mm | 0.0774 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a back focus of 26.82 mm at the wide end, in air. It agrees with an object about
  1.4 m away; at that distance the image is at the last surface.
- K is 0 for a sphere, as in the usual formula.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
