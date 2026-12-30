# Zoom projection lens, 12 elements, 15.98 to 30.98 mm, f/2.29 to 3.38

- lens: US7529034B2/table-6
- source: US7529034B2
- example: Table 6 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.98 to 30.98
- f_number: 2.29 to 3.38
- half_field_deg: 32.895 to 18.01
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.98 to 30.98 mm at f/2.29 to 3.38. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d7 | d9 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 15.98 | 2.29 | 32.895 | 2.29 | 27.14 | 34 | 0.4958284 |
| 2 | 22.21 | 2.74 | 24.555 | 2.59 | 11.85 | 43.49 | 0.4922469 |
| 3 | 30.98 | 3.38 | 18.01 | 2.74 | 0.79 | 56.92 | 0.4723174 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.948 | 2 | 1.81474 / 37.03 | element 1, asphere |
| 2 | 13.594 | 6.39 | air |  |
| 3 | -25.563 | 3.42 | 1.702 / 40.18 | element 2 |
| 4 | 22.1 | 5.03 | 1.80518 / 25.46 | element 3 |
| 5 | -39.176 | 2.76 | air |  |
| 6 | -13.5 | 1.8 | 1.8061 / 40.73 | element 4 |
| 7 | -24.665 | d7 | air |  |
| 8 | -140.347 | 2.73 | 1.6968 / 55.48 | element 5 |
| 9 | -31.071 | d9 | air |  |
| 10 | 24.597 | 5.58 | 1.497 / 81.61 | element 6 |
| 11 | -88.532 | 0.2 | air |  |
| 12 | 36.575 | 2.43 | 1.497 / 81.61 | element 7 |
| 13 | 78.805 | 6.33 | air |  |
| 14 | -33.901 | 2 | 1.80139 / 45.45 | element 8 |
| 15 | -72.113 | 4.08 | air | asphere |
| 16 | -95.092 | 2.77 | 1.48749 / 70.45 | element 9 |
| 17 | -24.4 | 0.2 | air |  |
| 18 | -211.893 | 1.4 | 1.834 / 37.35 | element 10 |
| 19 | 20.018 | 5.81 | 1.48749 / 70.45 | element 11 |
| 20 | -29.068 | d20 | air |  |
| 21 | 53.034 | 2.8 | 1.80518 / 25.46 | element 12 |
| 22 | infinity | 0.66 | air |  |
| 23 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3.29127 | 3.23052E-05 | -8.50257E-08 | 1.33452E-09 | -8.49431E-12 | 2.85875E-14 |
| 15 | -3.70901 | 2.43282E-05 | 1.46586E-09 | -1.94554E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.98 | mm | 0.0639 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 22.21 | mm | 0.0888 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 30.98 | mm | 0.124 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
