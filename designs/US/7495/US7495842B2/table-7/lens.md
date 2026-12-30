# Zoom projection lens, 12 elements, 15.89 to 30.71 mm, f/2.29 to 3.29

- lens: US7495842B2/table-7
- source: US7495842B2
- example: Table 7 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.89 to 30.71
- f_number: 2.29 to 3.29
- half_field_deg: 33.02 to 18.255
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.89 to 30.71 mm at f/2.29 to 3.29. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.89 | 2.29 | 33.02 | 2.64 | 22.43 | 34 | 0.5018786 |
| 2 | 23.84 | 2.8 | 23.055 | 5.29 | 8.11 | 45.67 | 0.4960649 |
| 3 | 30.71 | 3.29 | 18.255 | 1.01 | 1.04 | 57.02 | 0.4714901 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.331 | 2.65 | 1.48749 / 70.45 | element 1 |
| 2 | -303.496 | d2 | air |  |
| 3 | 81.638 | 2 | 1.80139 / 45.45 | element 2, asphere |
| 4 | 14.261 | 4.85 | air |  |
| 5 | -64.747 | 2.93 | 1.8042 / 46.49 | element 3 |
| 6 | 79.411 | 5.2 | 1.6727 / 32.17 | element 4 |
| 7 | -36.887 | 3.38 | air |  |
| 8 | -15.018 | 3.87 | 1.8042 / 46.49 | element 5 |
| 9 | -34.92 | 0.2 | air |  |
| 10 | 276.839 | 2.57 | 1.80518 / 25.46 | element 6 |
| 11 | -73.119 | d11 | air |  |
| 12 | 26.967 | 6.41 | 1.60311 / 60.74 | element 7 |
| 13 | -74.875 | 5.64 | air |  |
| 14 | -31.408 | 1 | 1.7859 / 43.93 | element 8 |
| 15 | 25.349 | 4.2 | 1.66955 / 55.4 | element 9 |
| 16 | -84.413 | 0.2 | air | asphere |
| 17 | 35.735 | 8.45 | 1.497 / 81.61 | element 10 |
| 18 | -24.084 | 1.15 | air |  |
| 19 | -309.498 | 1.2 | 1.8042 / 46.49 | element 11 |
| 20 | 19.1 | 7.84 | 1.48749 / 70.45 | element 12 |
| 21 | -34.234 | d21 | air |  |
| 22 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -45.2301 | 3.79673E-05 | -8.75838E-08 | 4.16658E-10 | -1.13312E-12 | 1.88606E-15 |
| 16 | -74.2508 | 1.47626E-05 | 8.87203E-08 | -9.8935E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.89 | mm | 0.0636 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 23.84 | mm | 0.0954 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 30.71 | mm | 0.123 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
