# Zoom projection lens, 14 elements, 15.89 to 30.7 mm, f/2.29 to 3.1

- lens: US7495842B2/table-1
- source: US7495842B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.89 to 30.7
- f_number: 2.29 to 3.1
- half_field_deg: 33.04 to 18.235
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.89 to 30.7 mm at f/2.29 to 3.1. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d13 | d25 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 15.89 | 2.29 | 33.04 | 1.03 | 24.03 | 34.81 | 0.4982609 |
| 2 | 23.82 | 2.69 | 23.055 | 4.73 | 8.68 | 46.47 | 0.4946274 |
| 3 | 30.7 | 3.1 | 18.235 | 1.05 | 1.06 | 57.76 | 0.4934531 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.997 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -408.172 | d2 | air |  |
| 3 | 85.92 | 2 | 1.76802 / 49.24 | element 2, asphere |
| 4 | 14.833 | 5.15 | air |  |
| 5 | -38.8 | 1.8 | 1.8042 / 46.49 | element 3 |
| 6 | 54.414 | 6.26 | 1.6727 / 32.17 | element 4 |
| 7 | -28.537 | 2.1 | air |  |
| 8 | -13.906 | 2.94 | 1.8042 / 46.49 | element 5 |
| 9 | -29.299 | 0.2 | air |  |
| 10 | 148.699 | 4.1 | 1.70154 / 41.15 | element 6 |
| 11 | -25.648 | 1 | air |  |
| 12 | -21.204 | 2.04 | 1.5592 / 53.9 | element 7 |
| 13 | -65.658 | d13 | air |  |
| 14 | 25.697 | 5.75 | 1.497 / 81.61 | element 8 |
| 15 | -83.974 | 0.21 | air |  |
| 16 | 37.525 | 3.04 | 1.497 / 81.61 | element 9 |
| 17 | 135.601 | 4.79 | air |  |
| 18 | -33.085 | 1.13 | 1.8042 / 46.49 | element 10 |
| 19 | 21.363 | 4.99 | 1.58913 / 61.25 | element 11 |
| 20 | -95.528 | 0.2 | air | asphere |
| 21 | 38.116 | 6.07 | 1.54072 / 47.18 | element 12 |
| 22 | -27.327 | 0.2 | air |  |
| 23 | -133.089 | 1.64 | 1.8061 / 40.73 | element 13 |
| 24 | 20.534 | 8.08 | 1.48749 / 70.45 | element 14 |
| 25 | -29.43 | d25 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -121.455 | 5.87331E-05 | -2.41153E-07 | 1.95854E-09 | -9.59617E-12 | 2.58817E-14 |
| 20 | -38.0909 | 2.22343E-05 | 2.41117E-08 | -4.79864E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.89 | mm | 0.0636 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 23.82 | mm | 0.0953 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30.7 | mm | 0.123 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
