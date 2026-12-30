# Zoom projection lens, 15 elements, 15.91 to 30.78 mm, f/2.29 to 3.24

- lens: US7548378B2/table-4
- source: US7548378B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.78
- f_number: 2.29 to 3.24
- half_field_deg: 33.035 to 18.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.78 mm at f/2.29 to 3.24. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.035 | 1.32 | 4.72 | 25.56 | 34 | 0.4880088 |
| 2 | 22.17 | 2.66 | 24.73 | 6.58 | 3.87 | 11.95 | 43.19 | 0.4743629 |
| 3 | 30.78 | 3.24 | 18.4 | 4.07 | 3.48 | 0.79 | 57.25 | 0.4471278 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.409 | 2.2 | 1.48749 / 70.45 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 94.316 | 2 | 1.8061 / 40.4 | element 2, asphere |
| 4 | 14.076 | 5.58 | air |  |
| 5 | -32.666 | 1.65 | 1.834 / 37.35 | element 3 |
| 6 | 61.626 | 4.14 | 1.68893 / 31.16 | element 4 |
| 7 | -21.021 | 1.12 | air |  |
| 8 | -14.98 | 1.81 | 1.8042 / 46.49 | element 5 |
| 9 | -48.956 | 0.2 | air |  |
| 10 | infinity | 2.6 | 1.7847 / 26.1 | element 6 |
| 11 | -35.688 | d11 | air |  |
| 12 | -15.385 | 1.55 | 1.6727 / 32.17 | element 7 |
| 13 | -21.213 | 0.2 | air |  |
| 14 | infinity | 2.32 | 1.53172 / 48.84 | element 8 |
| 15 | -51.631 | d15 | air |  |
| 16 | 27.864 | 5.33 | 1.497 / 81.61 | element 9 |
| 17 | -70.093 | 0.2 | air |  |
| 18 | 58.924 | 2.5 | 1.48749 / 70.45 | element 10 |
| 19 | 663.232 | 7.52 | air |  |
| 20 | -27.586 | 4.23 | 1.8061 / 40.4 | element 11 |
| 21 | -75.819 | 4.48 | air | asphere |
| 22 | -144.15 | 3.15 | 1.62004 / 36.3 | element 12 |
| 23 | -28.409 | 0.2 | air |  |
| 24 | -4677.105 | 1.4 | 1.8061 / 33.27 | element 13 |
| 25 | 21.484 | 7.36 | 1.497 / 81.61 | element 14 |
| 26 | -31.018 | d26 | air |  |
| 27 | -100 | 3 | 1.76182 / 26.61 | element 15 |
| 28 | -44 | 0.66 | air |  |
| 29 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 3.58348 | 4.02837E-05 | -1.20089E-07 | 1.28696E-09 | -7.56961E-12 | 2.3957E-14 |
| 21 | 19.1524 | 2.44459E-05 | 2.08409E-09 | 2.10206E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 22.17 | mm | 0.0887 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 30.78 | mm | 0.123 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
