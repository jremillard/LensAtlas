# Zoom projection lens, 14 elements, 15.94 to 30.9 mm, f/2.29 to 3.12

- lens: US7545581B2/table-1
- source: US7545581B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.9
- f_number: 2.29 to 3.12
- half_field_deg: 33 to 18.385
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.9 mm at f/2.29 to 3.12. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d11 | d23 | d27 |
|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 33 | 25.48 | 34 | 0.4904364 |
| 2 | 23.94 | 2.73 | 23.27 | 8.62 | 47.3 | 0.4800448 |
| 3 | 30.9 | 3.12 | 18.385 | 1.07 | 58.88 | 0.4434698 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.249 | 2.76 | 1.7433 / 49.33 | element 1, asphere |
| 2 | 15.711 | 5.95 | air |  |
| 3 | -44.636 | 1.8 | 1.7859 / 43.93 | element 2 |
| 4 | 17.034 | 6.01 | 1.6932 / 33.7 | element 3 |
| 5 | -31.59 | 2.84 | air |  |
| 6 | -13.453 | 4.35 | 1.7725 / 49.65 | element 4 |
| 7 | -31.081 | 0.2 | air |  |
| 8 | 139.223 | 4.13 | 1.7725 / 49.65 | element 5 |
| 9 | -26.984 | 0.72 | air |  |
| 10 | -22.06 | 2 | 1.5168 / 64.2 | element 6 |
| 11 | -108.067 | d11 | air |  |
| 12 | 27.284 | 5.52 | 1.497 / 81.61 | element 7 |
| 13 | -97.601 | 0.2 | air |  |
| 14 | 36.614 | 3.26 | 1.48749 / 70.45 | element 8 |
| 15 | 143.93 | 7.14 | air |  |
| 16 | -31.939 | 1 | 1.8042 / 46.49 | element 9 |
| 17 | 20.497 | 4.96 | 1.58313 / 59.46 | element 10 |
| 18 | -157.78 | 0.2 | air | asphere |
| 19 | 37.261 | 5.91 | 1.58913 / 61.25 | element 11 |
| 20 | -30.03 | 0.46 | air |  |
| 21 | -195.242 | 1.2 | 1.8042 / 46.49 | element 12 |
| 22 | 20.056 | 8.3 | 1.48746 / 70.45 | element 13 |
| 23 | -30.312 | d23 | air |  |
| 24 | -100 | 3 | 1.80518 / 25.46 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -91.2626 | 6.66059E-05 | -2.77212E-07 | 2.10846E-09 | -9.23095E-12 | 2.10007E-14 |
| 18 | -64.2127 | 2.2674E-05 | 8.34342E-09 | -5.16877E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 23.94 | mm | 0.0958 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30.9 | mm | 0.124 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
