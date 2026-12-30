# Zoom projection lens, 14 elements, 15.94 to 30.95 mm, f/2.29 to 3.48

- lens: US7545581B2/table-7
- source: US7545581B2
- example: Table 7 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.95
- f_number: 2.29 to 3.48
- half_field_deg: 32.945 to 18.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.95 mm at f/2.29 to 3.48. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d11 | d23 | d25 |
|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 32.945 | 22.99 | 34 | 3.123569 |
| 2 | 23.95 | 2.92 | 22.95 | 7.85 | 47.89 | 3.113977 |
| 3 | 30.95 | 3.48 | 18.05 | 1.05 | 59.99 | 3.10652 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.168 | 2.04 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 14.893 | 4.95 | air |  |
| 3 | -46.474 | 1.8 | 1.8042 / 46.49 | element 2 |
| 4 | 19.087 | 7.85 | 1.7495 / 35.04 | element 3 |
| 5 | -40.355 | 2.61 | air |  |
| 6 | -13.093 | 3.03 | 1.7433 / 49.23 | element 4 |
| 7 | -27.949 | 0.2 | air |  |
| 8 | 617.943 | 4.14 | 1.8042 / 46.49 | element 5 |
| 9 | -25.015 | 0.72 | air |  |
| 10 | -21.236 | 2 | 1.48749 / 70.45 | element 6 |
| 11 | -67.685 | d11 | air |  |
| 12 | 27.15 | 5.65 | 1.497 / 81.61 | element 7 |
| 13 | -82.549 | 0.2 | air |  |
| 14 | 38.026 | 6 | 1.48749 / 70.45 | element 8 |
| 15 | 169.85 | 3.64 | air |  |
| 16 | -29.711 | 1.64 | 1.8042 / 46.49 | element 9 |
| 17 | 18.448 | 5.23 | 1.58313 / 59.46 | element 10 |
| 18 | -100.913 | 0.2 | air | asphere |
| 19 | 39.634 | 5.66 | 1.58913 / 61.25 | element 11 |
| 20 | -25.354 | 1.4 | air |  |
| 21 | -466.519 | 3.77 | 1.8042 / 46.49 | element 12 |
| 22 | 18.334 | 6 | 1.48749 / 70.45 | element 13 |
| 23 | -49.746 | d23 | air |  |
| 24 | 50.919 | 3 | 1.72 / 50.35 | element 14 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -101.777 | 6.56382E-05 | -2.45691E-07 | 1.97656E-09 | -9.49186E-12 | 2.59585E-14 |
| 18 | -125.077 | 7.31679E-06 | 7.06823E-08 | -2.01302E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 23.95 | mm | 0.0958 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 30.95 | mm | 0.124 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies 3.1 mm behind the last surface at all positions, not 0.5 mm as in the other tables
  of the patent. One of the plane-side spaces may be misprinted. The focal lengths agree.
- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
