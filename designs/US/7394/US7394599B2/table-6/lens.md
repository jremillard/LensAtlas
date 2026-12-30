# Zoom projection lens, 14 elements, 15.92 to 30.86 mm, f/2.29 to 3.21

- lens: US7394599B2/table-6
- source: US7394599B2
- example: Table 6 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.92 to 30.86
- f_number: 2.29 to 3.21
- half_field_deg: 33.015 to 18.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.92 to 30.86 mm at f/2.29 to 3.21. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 15.92 | 2.29 | 33.015 | 1.04 | 26.26 | 34 | 0.4864012 |
| 2 | 23.93 | 2.69 | 23.12 | 5.08 | 9.45 | 46.77 | 0.4878176 |
| 3 | 30.86 | 3.21 | 18.41 | 1.04 | 1.07 | 59.18 | 0.494618 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.798 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -282.219 | d2 | air |  |
| 3 | 65.976 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 13.044 | 5.02 | air |  |
| 5 | -81.652 | 1.8 | 1.8042 / 46.5 | element 3 |
| 6 | 22.846 | 4.41 | 1.78472 / 25.72 | element 4 |
| 7 | -62.583 | 3.86 | air |  |
| 8 | -13.373 | 5.75 | 1.8042 / 46.5 | element 5 |
| 9 | -27.903 | 0.2 | air |  |
| 10 | 278.953 | 2.88 | 1.6968 / 55.46 | element 6 |
| 11 | -55.288 | d11 | air |  |
| 12 | 27.448 | 5.38 | 1.497 / 81.61 | element 7 |
| 13 | -115.703 | 0.2 | air |  |
| 14 | 37.901 | 3.2 | 1.497 / 81.61 | element 8 |
| 15 | 149.816 | 8.22 | air |  |
| 16 | -32.155 | 1 | 1.8061 / 40.73 | element 9 |
| 17 | 19.651 | 5.07 | 1.58313 / 59.46 | element 10 |
| 18 | -125.719 | 0.2 | air | asphere |
| 19 | 34.596 | 6.04 | 1.56732 / 42.85 | element 11 |
| 20 | -29.451 | 0.2 | air |  |
| 21 | -136.481 | 1.2 | 1.7859 / 43.93 | element 12 |
| 22 | 20.45 | 8.66 | 1.48749 / 70.45 | element 13 |
| 23 | -28.966 | d23 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -27.1043 | 4.69771E-05 | -1.08317E-07 | 5.78642E-10 | -1.69413E-12 | 3.57324E-15 |
| 18 | -8.65906 | 2.51617E-05 | 1.06701E-08 | -3.55343E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.92 | mm | 0.0637 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 23.93 | mm | 0.0957 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 30.86 | mm | 0.123 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
