# Zoom projection lens, 13 elements, 15.94 to 30.72 mm, f/2.29 to 3.21

- lens: US7495841B2/table-4
- source: US7495841B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.72
- f_number: 2.29 to 3.21
- half_field_deg: 32.97 to 18.195
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.72 mm at f/2.29 to 3.21. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d9 | d12 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 32.97 | 0.89 | 2.44 | 24.45 | 34 | 0.5006385 |
| 2 | 22.12 | 2.64 | 24.59 | 5.6 | 2.22 | 11.42 | 42.54 | 0.4749332 |
| 3 | 30.72 | 3.21 | 18.195 | 3.11 | 2.12 | 0.79 | 55.76 | 0.4622231 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.995 | 2.2 | 1.48749 / 70.45 | element 1 |
| 2 | -286.169 | d2 | air |  |
| 3 | 84.684 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 14.77 | 7.45 | air |  |
| 5 | -21.609 | 1.5 | 1.8042 / 46.49 | element 3 |
| 6 | 399.999 | 3.15 | 1.80518 / 25.46 | element 4 |
| 7 | -23.096 | 1.6 | air |  |
| 8 | -13.365 | 1.4 | 1.8061 / 33.27 | element 5 |
| 9 | -23.388 | d9 | air |  |
| 10 | 165.654 | 4.49 | 1.59551 / 39.22 | element 6 |
| 11 | -16.689 | 1.2 | 1.8061 / 40.73 | element 7 |
| 12 | -34.878 | d12 | air |  |
| 13 | 23.629 | 5.87 | 1.497 / 81.61 | element 8 |
| 14 | -51.401 | 3.26 | air |  |
| 15 | 155.893 | 2 | 1.48749 / 70.45 | element 9 |
| 16 | -234.303 | 1.61 | air |  |
| 17 | -28.52 | 2 | 1.80139 / 45.45 | element 10 |
| 18 | -75.991 | 5.58 | air | asphere |
| 19 | -116.706 | 4.44 | 1.56732 / 42.84 | element 11 |
| 20 | -24.06 | 0.2 | air |  |
| 21 | 400 | 1.4 | 1.801 / 34.97 | element 12 |
| 22 | 19.306 | 7.53 | 1.497 / 81.61 | element 13 |
| 23 | -39.014 | d23 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.984074 | 3.59269E-05 | -1.00683E-07 | 1.34019E-09 | -8.31337E-12 | 2.70068E-14 |
| 18 | -0.0338644 | 2.52021E-05 | 1.42373E-08 | -3.00217E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 22.12 | mm | 0.0885 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 30.72 | mm | 0.123 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
