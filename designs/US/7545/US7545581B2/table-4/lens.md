# Zoom projection lens, 13 elements, 15.94 to 30.92 mm, f/2.29 to 3.39

- lens: US7545581B2/table-4
- source: US7545581B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.92
- f_number: 2.29 to 3.39
- half_field_deg: 32.945 to 18.34
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.92 mm at f/2.29 to 3.39. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d9 | d21 | d25 |
|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 32.945 | 19.93 | 34.02 | 0.4988167 |
| 2 | 23.96 | 2.88 | 23.185 | 6.85 | 48.1 | 0.506402 |
| 3 | 30.92 | 3.39 | 18.34 | 1 | 60.33 | 0.5054338 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.211 | 2 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 12.73 | 5.7 | air |  |
| 3 | -66.233 | 8.01 | 1.7725 / 49.65 | element 2 |
| 4 | 34.234 | 5.73 | 1.80518 / 25.46 | element 3 |
| 5 | -101.294 | 3.62 | air |  |
| 6 | -14.523 | 3.79 | 1.8042 / 46.49 | element 4 |
| 7 | -33.376 | 0.2 | air |  |
| 8 | -1300.557 | 2.75 | 1.702 / 40.18 | element 5 |
| 9 | -46.531 | d9 | air |  |
| 10 | 21.419 | 6.18 | 1.497 / 81.61 | element 6 |
| 11 | -126.417 | 0.2 | air |  |
| 12 | 35.689 | 4.05 | 1.497 / 81.61 | element 7 |
| 13 | -129.463 | 2.16 | air |  |
| 14 | -50.18 | 1.2 | 1.7725 / 49.65 | element 8 |
| 15 | 37.226 | 3 | 1.5425 / 62.9 | element 9 |
| 16 | -285.047 | 4.42 | air | asphere |
| 17 | -150.203 | 1.2 | 1.8045 / 39.63 | element 10 |
| 18 | 24.526 | 6.3 | 1.48749 / 70.45 | element 11 |
| 19 | -31.324 | 0.23 | air |  |
| 20 | -224.703 | 3.97 | 1.497 / 81.61 | element 12 |
| 21 | -30.731 | d21 | air |  |
| 22 | -100 | 3 | 1.8061 / 40.73 | element 13 |
| 23 | -44 | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -5.59066 | 5.06291E-05 | -5.42667E-08 | 4.96476E-10 | -1.57532E-12 | 4.85174E-15 |
| 16 | 80.632 | 4.60826E-05 | 1.33836E-08 | 2.38822E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 23.96 | mm | 0.0958 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 30.92 | mm | 0.124 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
