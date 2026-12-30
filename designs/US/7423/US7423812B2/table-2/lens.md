# Zoom projection lens, 13 elements, 15.91 to 30.79 mm, f/2.29 to 3.28

- lens: US7423812B2/table-2
- source: US7423812B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.79
- f_number: 2.29 to 3.28
- half_field_deg: 32.7 to 18.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.79 mm at f/2.29 to 3.28. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d13 | d22 | d26 |
|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 32.7 | 28.16 | 34.01 | 0.5108281 |
| 2 | 22.21 | 2.7 | 24.63 | 12.2 | 44.05 | 0.5184998 |
| 3 | 30.79 | 3.28 | 18.2 | 0.79 | 57.98 | 0.5095535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.137 | 2 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 14.324 | 5.72 | air |  |
| 3 | -33.506 | 1.92 | 1.8042 / 46.49 | element 2 |
| 4 | 41.267 | 5.14 | 1.58144 / 40.89 | element 3 |
| 5 | -17.093 | 0.99 | air |  |
| 6 | -13.995 | 1.4 | 1.8042 / 46.49 | element 4 |
| 7 | -49.011 | 0.2 | air |  |
| 8 | 486.144 | 2.93 | 1.80518 / 25.46 | element 5 |
| 9 | -30.457 | 3.26 | air |  |
| 10 | -16.346 | 1.4 | 1.7495 / 35.04 | element 6 |
| 11 | -27.672 | 0.2 | air |  |
| 12 | -180.006 | 2.81 | 1.48749 / 70.45 | element 7 |
| 13 | -30.68 | d13 | air |  |
| 14 | 27.487 | 5.17 | 1.56907 / 71.3 | element 8 |
| 15 | -72.005 | 8.74 | air |  |
| 16 | -32.214 | 2 | 1.80486 / 24.74 | element 9 |
| 17 | -69.728 | 7.08 | air | asphere |
| 18 | -248.112 | 5.94 | 1.69895 / 30.05 | element 10 |
| 19 | -28.665 | 0.2 | air |  |
| 20 | 162.985 | 1.2 | 1.8061 / 33.27 | element 11 |
| 21 | 18.495 | 6.62 | 1.497 / 81.61 | element 12 |
| 22 | -66.141 | d22 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.6 | element 13 |
| 24 | -44 | 0.66 | air |  |
| 25 | infinity | 3 | 1.48736 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.19246 | 4.57553E-05 | -9.29529E-08 | 1.32572E-09 | -8.42886E-12 | 2.98603E-14 |
| 17 | 0 | 2.08086E-05 | 1.38707E-08 | -1.31164E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 22.21 | mm | 0.0888 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.79 | mm | 0.123 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
