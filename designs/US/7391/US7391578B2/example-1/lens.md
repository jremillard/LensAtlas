# Zoom projection lens, 10 elements, 18.41 to 22.09 mm, f/2.61 to 2.91

- lens: US7391578B2/example-1
- source: US7391578B2
- example: Design example in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 18.41 to 22.09
- f_number: 2.61 to 2.91
- half_field_deg: 38.3 to 33.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Olympus for a projector. The rows run from the screen side to the display.
It has 10 elements and 5 aspheric surfaces. The focal length is 18.41 to 22.09 mm at f/2.61 to 2.91,
with a half field of 38.3 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d8 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.41 | 1600 | 2.61 | 38.3 | 13.427 | 21.72 | 0.01756393 |
| 2 | 20.16 | 1600.243 | 2.75 | 35.8 | 10.656 | 24.248 | 0.01822763 |
| 3 | 22.09 | 1600 | 2.91 | 33.3 | 8.118 | 27.029 | 0.01907349 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.83 | 2.5 | 1.72916 / 54.7 | element 1 |
| 2 | 17.58 | 6.3 | air |  |
| 3 | 665.83 | 2.5 | 1.52542 / 55.8 | element 2, asphere |
| 4 | 69.18 | 3.2 | air | asphere |
| 5 | 166.23 | 1.8 | 1.48749 / 70.2 | element 3 |
| 6 | 17.41 | 7.1 | air |  |
| 7 | 25.87 | 3.9 | 1.84666 / 23.8 | element 4 |
| 8 | 42.17 | d8 | air |  |
| 9 | 65.32 | 2 | 1.69895 / 30.1 | element 5 |
| 10 | 15.24 | 6.8 | 1.8061 / 40.7 | element 6 |
| 11 | -138.75 | 1.75 | air | asphere |
| 12 | -48.58 | 3 | 1.51742 / 52.4 | element 7 |
| 13 | -22.84 | 4.25 | air |  |
| 14 | 130.51 | 3.7 | 1.58313 / 59.5 | element 8, asphere |
| 15 | -22.58 | 0.2 | air | asphere |
| 16 | 45.37 | 1.3 | 1.84666 / 23.8 | element 9 |
| 17 | 16.53 | d17 | air |  |
| 18 | 35 | 20 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 3 | 1.48749 / 70.4 | glass block or cover glass |
| 21 | infinity | 0.483 | air |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -998.9996 | 1.0275E-04 | -3.4111E-07 | 1.0817E-09 | -2.0312E-12 |
| 4 | 17.8901 | 8.7572E-05 | -3.4237E-07 | 5.8772E-10 | -2.2013E-12 |
| 11 | -9.2787 | 4.4718E-05 | 5.9094E-08 | 2.5226E-10 | -3.8522E-13 |
| 14 | 43.7802 | -8.1119E-06 | -2.8538E-08 | 9.7309E-11 | -3.2634E-12 |
| 15 | 0.0024 | 4.3557E-07 | -3.3543E-08 | -2.4506E-10 | -1.4521E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.41 | mm | 0.0736 | printed | Design example in text.md |
| f_2 | focal length | position 2 | 20.16 | mm | 0.0806 | printed | Design example in text.md |
| f_3 | focal length | position 3 | 22.09 | mm | 0.0884 | printed | Design example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
