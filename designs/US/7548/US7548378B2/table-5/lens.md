# Zoom projection lens, 15 elements, 15.87 to 30.69 mm, f/2.28 to 3.26

- lens: US7548378B2/table-5
- source: US7548378B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.87 to 30.69
- f_number: 2.28 to 3.26
- half_field_deg: 33.095 to 18.465
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.87 to 30.69 mm at f/2.28 to 3.26. The last two surfaces are the cover glass of the display.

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
| 1 | 15.87 | 2.28 | 33.095 | 1.4 | 4.34 | 25.77 | 34 | 0.5136955 |
| 2 | 22.18 | 2.67 | 23.22 | 6.69 | 3.72 | 11.8 | 43.29 | 0.5211334 |
| 3 | 30.69 | 3.26 | 18.465 | 4.16 | 3.22 | 0.79 | 57.34 | 0.4980096 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.697 | 2.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 85.134 | 2 | 1.8061 / 40.71 | element 2, asphere |
| 4 | 14.034 | 5.97 | air |  |
| 5 | -24.421 | 1.5 | 1.834 / 37.35 | element 3 |
| 6 | 48.294 | 5.19 | 1.6727 / 32.17 | element 4 |
| 7 | -16.154 | 0.61 | air |  |
| 8 | -14.156 | 1.5 | 1.801 / 34.97 | element 5 |
| 9 | -42.422 | 0.2 | air |  |
| 10 | 411.694 | 2.74 | 1.80518 / 25.46 | element 6 |
| 11 | -36.238 | d11 | air |  |
| 12 | -17.292 | 1.4 | 1.7847 / 26.1 | element 7 |
| 13 | -26.442 | 0.2 | air |  |
| 14 | -218.931 | 1.96 | 1.76182 / 26.61 | element 8 |
| 15 | -54.642 | d15 | air |  |
| 16 | 25.004 | 5.21 | 1.497 / 81.61 | element 9 |
| 17 | -130.032 | 0.2 | air |  |
| 18 | 42.548 | 2.76 | 1.48749 / 70.45 | element 10 |
| 19 | 299.97 | 8.18 | air |  |
| 20 | -59.829 | 2 | 1.7433 / 49.23 | element 11, asphere |
| 21 | 139.104 | 4.17 | air |  |
| 22 | -155.897 | 1.4 | 1.8061 / 33.27 | element 12 |
| 23 | 26.213 | 5.37 | 1.48749 / 70.45 | element 13 |
| 24 | -33.016 | 0.2 | air |  |
| 25 | -224.654 | 4.31 | 1.497 / 81.61 | element 14 |
| 26 | -23.497 | d26 | air |  |
| 27 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 28 | -44 | 0.66 | air |  |
| 29 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.297972 | 4.04979E-05 | -1.59888E-07 | 2.13152E-09 | -1.46011E-11 | 4.55353E-14 |
| 20 | -0.46007 | -3.33871E-05 | -3.39799E-09 | 9.18212E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.87 | mm | 0.0635 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 22.18 | mm | 0.0887 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30.69 | mm | 0.123 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
