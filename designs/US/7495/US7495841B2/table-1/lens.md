# Zoom projection lens, 13 elements, 15.87 to 30.57 mm, f/2.29 to 3.25

- lens: US7495841B2/table-1
- source: US7495841B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.87 to 30.57
- f_number: 2.29 to 3.25
- half_field_deg: 33.075 to 18.265
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.87 to 30.57 mm at f/2.29 to 3.25. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.87 | 2.29 | 33.075 | 1.31 | 3.8 | 22.98 | 34 | 0.5264702 |
| 2 | 22.04 | 2.66 | 24.665 | 6.29 | 2.24 | 11.2 | 42.36 | 0.5415697 |
| 3 | 30.57 | 3.25 | 18.265 | 4.09 | 1.64 | 1 | 55.36 | 0.556231 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.374 | 2.2 | 1.5168 / 64.2 | element 1 |
| 2 | -399.78 | d2 | air |  |
| 3 | 90.75 | 2 | 1.80139 / 45.45 | element 2, asphere |
| 4 | 14.479 | 5.42 | air |  |
| 5 | -33.586 | 1.41 | 1.8042 / 46.49 | element 3 |
| 6 | 37.086 | 5.53 | 1.58144 / 40.89 | element 4 |
| 7 | -16.071 | 0.8 | air |  |
| 8 | -13.582 | 1.4 | 1.8042 / 46.49 | element 5 |
| 9 | -46.799 | 0.2 | air |  |
| 10 | infinity | 2.71 | 1.80518 / 25.46 | element 6 |
| 11 | -33.21 | d11 | air |  |
| 12 | -18.794 | 1.4 | 1.7495 / 35.04 | element 7 |
| 13 | -27.562 | 0.2 | air |  |
| 14 | infinity | 2.3 | 1.497 / 81.61 | element 8 |
| 15 | -50.122 | d15 | air |  |
| 16 | 25.357 | 4.88 | 1.56907 / 71.3 | element 9 |
| 17 | -69.849 | 8.9 | air |  |
| 18 | -26.214 | 2 | 1.80486 / 24.74 | element 10 |
| 19 | -54.485 | 5.06 | air | asphere |
| 20 | 181.629 | 4.04 | 1.69895 / 30.05 | element 11 |
| 21 | -25.547 | 0.2 | air |  |
| 22 | -105.282 | 1.2 | 1.8061 / 33.27 | element 12 |
| 23 | 19.335 | 6.38 | 1.497 / 81.61 | element 13 |
| 24 | -36.28 | d24 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 4.4908 | 3.30822E-05 | -1.12233E-07 | 1.27961E-09 | -7.91536E-12 | 2.47526E-14 |
| 19 | 0 | 2.98111E-05 | 2.98142E-08 | -2.99724E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.87 | mm | 0.0635 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 22.04 | mm | 0.0882 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30.57 | mm | 0.122 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
