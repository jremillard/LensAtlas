# Zoom projection lens, 14 elements, 15.95 to 30.88 mm, f/2.29 to 3.33

- lens: US7548378B2/table-10
- source: US7548378B2
- example: Table 10 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.95 to 30.88
- f_number: 2.29 to 3.33
- half_field_deg: 32.975 to 18.345
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.95 to 30.88 mm at f/2.29 to 3.33. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d13 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.95 | 2.29 | 32.975 | 1.12 | 2.77 | 26.33 | 34 | 0.5021178 |
| 2 | 22.21 | 2.64 | 24.625 | 6.41 | 2.73 | 12.25 | 42.83 | 0.5009818 |
| 3 | 30.88 | 3.33 | 18.345 | 3.91 | 2.63 | 0.79 | 56.89 | 0.4944993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.374 | 2.38 | 1.48749 / 70.45 | element 1 |
| 2 | -400 | d2 | air |  |
| 3 | 84.321 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 13.466 | 6.83 | air |  |
| 5 | -25.35 | 1.5 | 1.67003 / 47.19 | element 3 |
| 6 | 41.963 | 3.71 | 1.7552 / 27.53 | element 4 |
| 7 | -26.795 | 1.96 | air |  |
| 8 | -12.935 | 1.4 | 1.8042 / 46.49 | element 5 |
| 9 | -32.918 | 0.2 | air |  |
| 10 | -168.775 | 2.35 | 1.48749 / 70.45 | element 6 |
| 11 | -34.504 | d11 | air |  |
| 12 | -228.61 | 2.32 | 1.54814 / 45.82 | element 7 |
| 13 | -37.524 | d13 | air |  |
| 14 | 25.334 | 5.73 | 1.497 / 81.61 | element 8 |
| 15 | -60.057 | 0.2 | air |  |
| 16 | 88.405 | 2 | 1.48749 / 70.45 | element 9 |
| 17 | 400 | 5.94 | air |  |
| 18 | -28.722 | 4.35 | 1.8061 / 40.88 | element 10 |
| 19 | -68.9 | 5.69 | air | asphere |
| 20 | -269.761 | 3.83 | 1.58144 / 40.89 | element 11 |
| 21 | -25.902 | 0.2 | air |  |
| 22 | -400 | 1.4 | 1.801 / 34.97 | element 12 |
| 23 | 21.188 | 6.98 | 1.497 / 81.61 | element 13 |
| 24 | -36.008 | d24 | air |  |
| 25 | -100 | 3 | 1.7725 / 49.6 | element 14 |
| 26 | -44 | 0.66 | air |  |
| 27 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.0796038 | 3.97652E-05 | -1.14829E-07 | 1.25128E-09 | -7.25279E-12 | 2.31217E-14 |
| 19 | 8.42575 | 2.56255E-05 | 1.41394E-08 | -2.1301E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.95 | mm | 0.0638 | printed | Table 10 in text.md |
| f_2 | focal length | position 2 | 22.21 | mm | 0.0888 | printed | Table 10 in text.md |
| f_3 | focal length | position 3 | 30.88 | mm | 0.124 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3 (211), A12: the patent prints -2.31217E-14, used is 2.31217E-14. With the printed sign
  the picture at the wide end is blurred by 0.2 mm at 0.7 of the field and by 0.8 mm near the edge.
  With plus it is sharp to about 0.01 mm at 0.7 of the field, as in the sister tables. They
  have a positive term of this size at this surface (2.77E-14 in table 9). No other single change does this.
- Surface 13 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
