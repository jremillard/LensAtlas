# Zoom projection lens, 14 elements, 15.97 to 30.93 mm, f/2.29 to 3.36

- lens: US7548378B2/table-13
- source: US7548378B2
- example: Table 13 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.97 to 30.93
- f_number: 2.29 to 3.36
- half_field_deg: 32.955 to 18.325
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.97 to 30.93 mm at f/2.29 to 3.36. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d12 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.97 | 2.29 | 32.955 | 1.1 | 2.51 | 27.47 | 34 | 0.5016644 |
| 2 | 22.21 | 2.66 | 24.65 | 6.49 | 2.6 | 12.76 | 43.23 | 0.4852045 |
| 3 | 30.93 | 3.36 | 18.325 | 4 | 2.66 | 0.79 | 57.63 | 0.4753218 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.357 | 2.2 | 1.48749 / 70.45 | element 1 |
| 2 | -268.981 | d2 | air |  |
| 3 | 65.581 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 14.158 | 6.88 | air |  |
| 5 | -25.359 | 2.61 | 1.8045 / 39.63 | element 3 |
| 6 | 56.772 | 3.48 | 1.7552 / 27.53 | element 4 |
| 7 | -25.942 | 1.87 | air |  |
| 8 | -12.954 | 2.38 | 1.8042 / 46.49 | element 5 |
| 9 | -25.472 | d9 | air |  |
| 10 | 265.85 | 4.47 | 1.62004 / 36.3 | element 6 |
| 11 | -16.565 | 1.2 | 1.8061 / 33.27 | element 7 |
| 12 | -32.133 | d12 | air |  |
| 13 | 24.895 | 6.18 | 1.497 / 81.61 | element 8 |
| 14 | -65.356 | 3.35 | air |  |
| 15 | 84.942 | 2 | 1.497 / 81.61 | element 9 |
| 16 | 338.34 | 3.31 | air |  |
| 17 | -32.787 | 2.41 | 1.8061 / 40.71 | element 10 |
| 18 | -82.105 | 7.68 | air | asphere |
| 19 | -129.084 | 3.44 | 1.56732 / 42.84 | element 11 |
| 20 | -27.164 | 0.2 | air |  |
| 21 | 240.548 | 1.4 | 1.8061 / 33.27 | element 12 |
| 22 | 20.115 | 6.9 | 1.48749 / 70.45 | element 13 |
| 23 | -42.244 | d23 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.6 | element 14 |
| 25 | -44 | 0.66 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.0118407 | 3.70732E-05 | -1.12388E-07 | 1.61873E-09 | -1.04618E-11 | 3.42039E-14 |
| 18 | 3.27488 | 2.15365E-05 | 1.13584E-08 | -5.26378E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.97 | mm | 0.0639 | printed | Table 13 in text.md |
| f_2 | focal length | position 2 | 22.21 | mm | 0.0888 | printed | Table 13 in text.md |
| f_3 | focal length | position 3 | 30.93 | mm | 0.124 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
