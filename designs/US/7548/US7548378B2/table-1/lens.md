# Zoom projection lens, 15 elements, 15.9 to 30.79 mm, f/2.29 to 3.22

- lens: US7548378B2/table-1
- source: US7548378B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.9 to 30.79
- f_number: 2.29 to 3.22
- half_field_deg: 33.05 to 18.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is 15.9
to 30.79 mm at f/2.29 to 3.22. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 19. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.9 | 2.29 | 33.05 | 1.31 | 4.49 | 25.7 | 34 | 0.5107504 |
| 2 | 22.11 | 2.65 | 24.79 | 6.55 | 3.88 | 12.02 | 43.04 | 0.5293556 |
| 3 | 30.79 | 3.22 | 18.4 | 4.05 | 3.5 | 0.81 | 57.14 | 0.5485576 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.271 | 2.2 | 1.48749 / 70.45 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 93.412 | 2 | 1.8061 / 40.88 | element 2, asphere |
| 4 | 14.595 | 5.65 | air |  |
| 5 | -28.314 | 1.96 | 1.834 / 37.35 | element 3 |
| 6 | 48.383 | 4.89 | 1.69895 / 30.05 | element 4 |
| 7 | -21.672 | 1.24 | air |  |
| 8 | -14.846 | 1.5 | 1.7859 / 44.2 | element 5 |
| 9 | -38.848 | 0.2 | air |  |
| 10 | infinity | 2.69 | 1.68893 / 31.16 | element 6 |
| 11 | -33.689 | d11 | air |  |
| 12 | -15.387 | 1.4 | 1.51823 / 58.9 | element 7 |
| 13 | -22.337 | 0.2 | air |  |
| 14 | infinity | 2.09 | 1.56883 / 56.36 | element 8 |
| 15 | -62.311 | d15 | air |  |
| 16 | 28.433 | 5.5 | 1.497 / 81.61 | element 9 |
| 17 | -57.785 | 0.24 | air |  |
| 18 | 62.421 | 2.5 | 1.48749 / 70.45 | element 10 |
| 19 | 757.773 | 5.77 | air |  |
| 20 | -29.495 | 4.8 | 1.8061 / 40.88 | element 11 |
| 21 | -81.841 | 6.23 | air | asphere |
| 22 | -118.782 | 3.09 | 1.67003 / 47.19 | element 12 |
| 23 | -29.877 | 0.2 | air |  |
| 24 | 195.066 | 1.4 | 1.834 / 37.35 | element 13 |
| 25 | 20.006 | 7.06 | 1.497 / 81.61 | element 14 |
| 26 | -38.261 | d26 | air |  |
| 27 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 28 | -44 | 0.66 | air |  |
| 29 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.104 | 4.0249E-05 | -1.1215E-07 | 1.36182E-09 | -8.48919E-12 | 2.81461E-14 |
| 21 | 19.294 | 2.01995E-05 | 1.93143E-09 | 1.27263E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.9 | mm | 0.0636 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 22.11 | mm | 0.0884 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30.79 | mm | 0.123 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 19 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
