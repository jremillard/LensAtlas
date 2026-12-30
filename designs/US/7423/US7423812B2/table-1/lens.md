# Zoom projection lens, 12 elements, 20.45 to 39.6 mm, f/2.29 to 3.24

- lens: US7423812B2/table-1
- source: US7423812B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.45 to 39.6
- f_number: 2.29 to 3.24
- half_field_deg: 32.28 to 18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 4 aspheric surfaces. The focal length is
20.45 to 39.6 mm at f/2.29 to 3.24. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d11 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 20.45 | 2.29 | 32.28 | 27.18 | 38 | 0.4283658 |
| 2 | 28.39 | 2.68 | 24.385 | 12.9 | 49.91 | 0.4159468 |
| 3 | 39.6 | 3.24 | 18 | 2.52 | 66.7 | 0.3802708 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.796 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.729 | 4.06 | air |  |
| 3 | 63.002 | 3.5 | 1.7433 / 49.3 | element 2, asphere |
| 4 | 32.461 | 5 | air | asphere |
| 5 | -31.302 | 1.29 | 1.713 / 53.94 | element 3 |
| 6 | 49.72 | 10 | 1.78472 / 25.72 | element 4 |
| 7 | -54.353 | 3.58 | air |  |
| 8 | -16.129 | 2 | 1.67003 / 47.2 | element 5 |
| 9 | -38.061 | 0.72 | air |  |
| 10 | -276.179 | 3.71 | 1.834 / 37.34 | element 6 |
| 11 | -43.234 | d11 | air |  |
| 12 | 28.06 | 10 | 1.5067 / 70.5 | element 7, asphere |
| 13 | -41.292 | 8.4 | air | asphere |
| 14 | -126.548 | 3.4 | 1.7995 / 42.34 | element 8 |
| 15 | 28.571 | 8 | 1.5168 / 64.2 | element 9 |
| 16 | -38.428 | 0.61 | air |  |
| 17 | 166.074 | 2 | 1.834 / 37.34 | element 10 |
| 18 | 22.399 | 8.8 | 1.5168 / 64.2 | element 11 |
| 19 | -45.004 | d19 | air |  |
| 20 | -100 | 3.5 | 1.71736 / 29.5 | element 12 |
| 21 | -44 | 0.7 | air |  |
| 22 | infinity | 3 | 1.48736 / 64.84 | cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 20 | 5.00621E-05 | 5.21431E-09 | -6.95822E-10 | 4.80824E-12 | -5.229E-16 |
| 4 | 5.32239 | 2.73787E-05 | 1.15978E-07 | -4.20733E-09 | 3.11199E-11 | -7.3559E-14 |
| 12 | -1 | -1.59809E-06 | 9.99217E-09 | -2.99692E-11 | 5.22826E-14 | 0 |
| 13 | -1 | 9.37081E-06 | 1.55876E-09 | -3.114E-11 | 6.43611E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.45 | mm | 0.0818 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 28.39 | mm | 0.114 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 39.6 | mm | 0.158 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
