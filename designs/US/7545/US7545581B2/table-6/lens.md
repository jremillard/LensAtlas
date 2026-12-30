# Zoom projection lens, 12 elements, 15.94 to 30.88 mm, f/2.29 to 3.32

- lens: US7545581B2/table-6
- source: US7545581B2
- example: Table 6 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.88
- f_number: 2.29 to 3.32
- half_field_deg: 33.01 to 18.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.88 mm at f/2.29 to 3.32. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d9 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 33.01 | 24.85 | 34 | 0.4963455 |
| 2 | 23.95 | 2.84 | 23.235 | 8.39 | 47.73 | 0.5100716 |
| 3 | 30.88 | 3.32 | 18.38 | 1.05 | 59.62 | 0.5155086 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.788 | 2 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 13.282 | 5.31 | air |  |
| 3 | -76.551 | 2.73 | 1.8061 / 40.73 | element 2 |
| 4 | 82.92 | 4.56 | 1.75211 / 25.05 | element 3 |
| 5 | -45.813 | 4.36 | air |  |
| 6 | -14.253 | 5.5 | 1.8042 / 46.49 | element 4 |
| 7 | -34.856 | 0.2 | air |  |
| 8 | 478.121 | 2.65 | 1.801 / 34.97 | element 5 |
| 9 | -59.611 | d9 | air |  |
| 10 | 27.38 | 5.49 | 1.56907 / 71.3 | element 6 |
| 11 | -90.092 | 8.31 | air |  |
| 12 | -32.07 | 1 | 1.8042 / 46.49 | element 7 |
| 13 | 36.112 | 3.7 | 1.58313 / 59.46 | element 8 |
| 14 | -93.385 | 0.2 | air | asphere |
| 15 | 38.028 | 7.2 | 1.497 / 81.61 | element 9 |
| 16 | -24.639 | 4.69 | air |  |
| 17 | -319.844 | 1.2 | 1.8042 / 46.49 | element 10 |
| 18 | 21.19 | 8.28 | 1.48749 / 70.45 | element 11 |
| 19 | -30.912 | d19 | air |  |
| 20 | -100 | 3 | 1.7495 / 35.04 | element 12 |
| 21 | -44 | 0.63 | air |  |
| 22 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -12.8615 | 5.04453E-05 | -7.94271E-08 | 4.98814E-10 | -1.33664E-12 | 3.21861E-15 |
| 14 | -35.0154 | 2.62467E-05 | 4.55817E-08 | -3.63834E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 23.95 | mm | 0.0958 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 30.88 | mm | 0.124 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
