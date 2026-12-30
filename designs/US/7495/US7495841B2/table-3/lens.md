# Zoom projection lens, 12 elements, 15.94 to 30.72 mm, f/2.29 to 3.23

- lens: US7495841B2/table-3
- source: US7495841B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.72
- f_number: 2.29 to 3.23
- half_field_deg: 32.955 to 18.19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.72 mm at f/2.29 to 3.23. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 32.955 | 0.94 | 1.64 | 24 | 34 | 0.5056774 |
| 2 | 22.17 | 2.66 | 24.51 | 5.65 | 1.29 | 11.1 | 42.54 | 0.4850705 |
| 3 | 30.72 | 3.23 | 18.19 | 3.16 | 1.1 | 0.79 | 55.55 | 0.4393288 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.932 | 2.2 | 1.48749 / 70.45 | element 1 |
| 2 | -217.678 | d2 | air |  |
| 3 | 88.368 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 14.052 | 7.6 | air |  |
| 5 | -25.318 | 2.69 | 1.62299 / 58.11 | element 3 |
| 6 | 323.119 | 2.68 | 1.80518 / 25.46 | element 4 |
| 7 | -32.527 | 2.04 | air |  |
| 8 | -13.683 | 1.4 | 1.8042 / 46.49 | element 5 |
| 9 | -27.209 | d9 | air |  |
| 10 | 946.502 | 3.02 | 1.53172 / 48.84 | element 6 |
| 11 | -28.286 | d11 | air |  |
| 12 | 22.112 | 5.58 | 1.497 / 81.61 | element 7 |
| 13 | -60.925 | 5.19 | air |  |
| 14 | 330.275 | 1.6 | 1.497 / 81.61 | element 8 |
| 15 | -593.952 | 1.87 | air |  |
| 16 | -23.262 | 1.6 | 1.80139 / 45.45 | element 9 |
| 17 | -64.985 | 4.04 | air | asphere |
| 18 | 1177.916 | 4.55 | 1.51823 / 58.96 | element 10 |
| 19 | -20.427 | 0.2 | air |  |
| 20 | 903.872 | 1.4 | 1.801 / 34.97 | element 11 |
| 21 | 21.729 | 6.23 | 1.48749 / 70.45 | element 12 |
| 22 | -36.939 | d22 | air |  |
| 23 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.457751 | 3.33516E-05 | -9.87538E-08 | 8.90413E-10 | -4.42113E-12 | 1.15077E-14 |
| 17 | 1.427 | 3.49513E-05 | 3.79813E-08 | -1.21165E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 22.17 | mm | 0.0887 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 30.72 | mm | 0.123 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
