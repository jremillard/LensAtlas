# Zoom projection lens, 17 elements, 15.91 to 30.8 mm, f/2.29 to 3.24

- lens: US7548378B2/table-14
- source: US7548378B2
- example: Table 14 in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.8
- f_number: 2.29 to 3.24
- half_field_deg: 33.05 to 18.39
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 17 elements and 1 aspheric surface. The focal length is 15.91
to 30.8 mm at f/2.29 to 3.24. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.05 | 1.28 | 7.24 | 22.98 | 34 | 0.4813475 |
| 2 | 22.18 | 2.66 | 24.7 | 6.59 | 4.63 | 11.03 | 43.24 | 0.4813026 |
| 3 | 30.8 | 3.24 | 18.39 | 4.08 | 3.1 | 0.79 | 57.51 | 0.4826121 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.996 | 2.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 85.452 | 2 | 1.80139 / 45.45 | element 2, asphere |
| 4 | 13.417 | 5.85 | air |  |
| 5 | -29.237 | 1 | 2.0816 / 30.38 | element 3 |
| 6 | 251.865 | 4.9 | 1.71736 / 29.5 | element 4 |
| 7 | -17.235 | 1.2 | air |  |
| 8 | -13.573 | 1.4 | 1.8042 / 46.49 | element 5 |
| 9 | -34.959 | 0.2 | air |  |
| 10 | 666.999 | 2.67 | 1.7495 / 35.04 | element 6 |
| 11 | -38.78 | d11 | air |  |
| 12 | -18.575 | 1.4 | 1.497 / 81.61 | element 7 |
| 13 | -27.646 | 0.2 | air |  |
| 14 | 1305.713 | 2.19 | 1.54814 / 45.82 | element 8 |
| 15 | -62.215 | d15 | air |  |
| 16 | infinity | 3.46 | 1.5924 / 68.3 | element 9 |
| 17 | -38.412 | 0.2 | air |  |
| 18 | 33.346 | 5.44 | 1.497 / 81.61 | element 10 |
| 19 | -34.334 | 1.4 | 1.7433 / 49.23 | element 11 |
| 20 | -90.473 | 5.15 | air |  |
| 21 | -31.96 | 1.4 | 1.7859 / 43.93 | element 12 |
| 22 | -86.3 | 9.75 | air |  |
| 23 | -61.115 | 2.56 | 1.71736 / 29.5 | element 13 |
| 24 | -28.886 | 0.2 | air |  |
| 25 | 86.185 | 1.4 | 2.0816 / 30.38 | element 14 |
| 26 | 20.818 | 5.21 | 1.497 / 81.61 | element 15 |
| 27 | -83.318 | 0.2 | air |  |
| 28 | 74.873 | 2.24 | 1.8042 / 46.49 | element 16 |
| 29 | -460.23 | d29 | air |  |
| 30 | -100 | 3 | 1.7725 / 49.6 | element 17 |
| 31 | -44 | 0.66 | air |  |
| 32 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -4.52661 | 3.94013E-05 | -1.12126E-07 | 1.17922E-09 | -7.11144E-12 | 2.31674E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 14 in text.md |
| f_2 | focal length | position 2 | 22.18 | mm | 0.0887 | printed | Table 14 in text.md |
| f_3 | focal length | position 3 | 30.8 | mm | 0.123 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
