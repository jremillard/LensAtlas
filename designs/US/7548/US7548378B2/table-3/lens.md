# Zoom projection lens, 15 elements, 15.94 to 30.82 mm, f/2.29 to 3.3

- lens: US7548378B2/table-3
- source: US7548378B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.82
- f_number: 2.29 to 3.3
- half_field_deg: 32.96 to 18.43
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.82 mm at f/2.29 to 3.3. The last two surfaces are the cover glass of the display.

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
| 1 | 15.94 | 2.29 | 32.96 | 4.94 | 6.6 | 24.9 | 34 | 0.5130611 |
| 2 | 22.06 | 2.72 | 25.065 | 11.18 | 4.24 | 10.81 | 44.21 | 0.5113894 |
| 3 | 30.82 | 3.3 | 18.43 | 8.65 | 3.38 | 0.79 | 57.62 | 0.5115963 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.706 | 1.5 | 1.51742 / 52.15 | element 1 |
| 2 | 26.702 | d2 | air |  |
| 3 | 52.986 | 2 | 1.8061 / 40.88 | element 2, asphere |
| 4 | 15.692 | 5.89 | air |  |
| 5 | -28.348 | 1.4 | 1.84666 / 23.78 | element 3 |
| 6 | 21.329 | 5.84 | 1.80518 / 25.46 | element 4 |
| 7 | -23.76 | 1.04 | air |  |
| 8 | -17.602 | 1.4 | 1.8042 / 46.49 | element 5 |
| 9 | -60.312 | 0.2 | air |  |
| 10 | infinity | 2.69 | 1.8061 / 33.27 | element 6 |
| 11 | -36.61 | d11 | air |  |
| 12 | -15.385 | 1.4 | 1.72 / 50.35 | element 7 |
| 13 | -22.998 | 0.2 | air |  |
| 14 | infinity | 2.01 | 1.72825 / 28.32 | element 8 |
| 15 | -66.643 | d15 | air |  |
| 16 | 28.336 | 5.38 | 1.48749 / 70.45 | element 9 |
| 17 | -64.387 | 0.22 | air |  |
| 18 | 55.705 | 2.5 | 1.48749 / 70.45 | element 10 |
| 19 | 401.322 | 8.05 | air |  |
| 20 | -24.214 | 3.15 | 1.8061 / 40.4 | element 11 |
| 21 | -58.187 | 3.42 | air | asphere |
| 22 | -153.991 | 3.58 | 1.5168 / 64.2 | element 12 |
| 23 | -23.915 | 0.2 | air |  |
| 24 | 1185.562 | 1.4 | 1.834 / 37.35 | element 13 |
| 25 | 20.98 | 6.96 | 1.497 / 81.61 | element 14 |
| 26 | -29.86 | d26 | air |  |
| 27 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 28 | -44 | 0.66 | air |  |
| 29 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -5.56535 | 4.12606E-05 | -6.21147E-08 | 1.19546E-09 | -7.99296E-12 | 2.83469E-14 |
| 21 | 2.40934 | 2.08022E-05 | -6.86044E-09 | -2.82434E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 22.06 | mm | 0.0882 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 30.82 | mm | 0.123 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
