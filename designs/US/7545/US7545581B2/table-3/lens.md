# Zoom projection lens, 12 elements, 15.94 to 30.9 mm, f/2.29 to 3.4

- lens: US7545581B2/table-3
- source: US7545581B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.9
- f_number: 2.29 to 3.4
- half_field_deg: 33 to 18.36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 3 aspheric surfaces. The focal length is
15.94 to 30.9 mm at f/2.29 to 3.4. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d7 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 33 | 23.29 | 34 | 0.4959122 |
| 2 | 23.94 | 2.73 | 23.215 | 7.93 | 47.45 | 0.4829925 |
| 3 | 30.9 | 3.4 | 18.36 | 1.04 | 59.15 | 0.476197 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.107 | 2.17 | 1.8208 / 42.71 | element 1, asphere |
| 2 | 11.904 | 6.18 | air |  |
| 3 | -39.176 | 5.7 | 1.70154 / 41.15 | element 2 |
| 4 | 40.479 | 7.66 | 1.80518 / 25.46 | element 3 |
| 5 | -33.708 | 1.8 | air |  |
| 6 | -13.671 | 6.34 | 1.81474 / 37.03 | element 4 |
| 7 | -24.545 | d7 | air | asphere |
| 8 | 27.854 | 4.95 | 1.48749 / 70.45 | element 5 |
| 9 | -164.307 | 0.2 | air |  |
| 10 | 43.524 | 3.39 | 1.497 / 81.61 | element 6 |
| 11 | -846.101 | 7.08 | air |  |
| 12 | -34.047 | 1 | 1.7725 / 49.65 | element 7 |
| 13 | 26.63 | 4.06 | 1.5425 / 62.9 | element 8 |
| 14 | -182.466 | 0.2 | air | asphere |
| 15 | 33.154 | 6.39 | 1.497 / 81.61 | element 9 |
| 16 | -27.304 | 0.28 | air |  |
| 17 | -518.291 | 1.34 | 1.834 / 37.35 | element 10 |
| 18 | 19.6 | 8.64 | 1.53172 / 48.87 | element 11 |
| 19 | -35.107 | d19 | air |  |
| 20 | -100 | 3 | 1.8061 / 33.27 | element 12 |
| 21 | -44 | 0.63 | air |  |
| 22 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -8.15768 | 7.64424E-05 | -1.82882E-07 | 1.62597E-09 | -7.77914E-12 | 2.57545E-14 |
| 7 | 0 | -8.0632E-06 | -1.62994E-08 | -1.92862E-12 | -2.17968E-13 | 0 |
| 14 | 114.147 | 3.33249E-05 | 1.89204E-08 | 1.76597E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 23.94 | mm | 0.0958 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 30.9 | mm | 0.124 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 8 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
