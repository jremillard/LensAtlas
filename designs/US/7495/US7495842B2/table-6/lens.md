# Zoom projection lens, 12 elements, 15.89 to 30.68 mm, f/2.29 to 3.25

- lens: US7495842B2/table-6
- source: US7495842B2
- example: Table 6 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.89 to 30.68
- f_number: 2.29 to 3.25
- half_field_deg: 33.035 to 18.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.89 to 30.68 mm at f/2.29 to 3.25. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 15.89 | 2.29 | 33.035 | 1.41 | 23.53 | 34 | 0.4948448 |
| 2 | 23.86 | 2.77 | 22.99 | 4.86 | 8.52 | 45.57 | 0.4904977 |
| 3 | 30.68 | 3.25 | 18.25 | 1.05 | 1.06 | 56.83 | 0.4818896 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.321 | 2.58 | 1.48748 / 70.45 | element 1 |
| 2 | -294.64 | d2 | air |  |
| 3 | 96.008 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 14.055 | 5.28 | air |  |
| 5 | -42.847 | 4.71 | 1.6968 / 55.48 | element 3 |
| 6 | 165.915 | 3.61 | 1.69895 / 30.05 | element 4 |
| 7 | -37.838 | 3.02 | air |  |
| 8 | -14.728 | 2.02 | 1.8042 / 46.49 | element 5 |
| 9 | -30.252 | 0.22 | air |  |
| 10 | 468.159 | 3.07 | 1.72825 / 28.31 | element 6 |
| 11 | -49.101 | d11 | air |  |
| 12 | 28.138 | 4.71 | 1.497 / 81.61 | element 7 |
| 13 | -121.549 | 0.22 | air |  |
| 14 | 64.515 | 4 | 1.48749 / 70.45 | element 8 |
| 15 | 737.958 | 7.01 | air |  |
| 16 | -27.173 | 4.93 | 1.76802 / 49.24 | element 9 |
| 17 | -109.789 | 0.22 | air | asphere |
| 18 | 37.639 | 6.74 | 1.497 / 81.61 | element 10 |
| 19 | -24.1 | 0.21 | air |  |
| 20 | 434.67 | 1.2 | 1.8061 / 40.73 | element 11 |
| 21 | 18.483 | 8.03 | 1.48749 / 70.45 | element 12 |
| 22 | -40.181 | d22 | air |  |
| 23 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -35.3015 | 3.57864E-05 | -7.50028E-08 | 3.57084E-10 | -9.77817E-13 | 1.98734E-15 |
| 17 | -67.7657 | 1.85843E-05 | 3.06965E-08 | 2.03862E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.89 | mm | 0.0636 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 23.86 | mm | 0.0954 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 30.68 | mm | 0.123 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
