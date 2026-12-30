# Zoom projection lens, 13 elements, 15.91 to 30.85 mm, f/2.29 to 3.4

- lens: US7394599B2/table-8
- source: US7394599B2
- example: Table 8 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.85
- f_number: 2.29 to 3.4
- half_field_deg: 33.01 to 18.385
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 3 aspheric surfaces. The focal length is
15.91 to 30.85 mm at f/2.29 to 3.4. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.01 | 1.04 | 25.23 | 34 | 0.4774168 |
| 2 | 23.9 | 2.69 | 23.12 | 4.92 | 9.14 | 46.21 | 0.4627441 |
| 3 | 30.85 | 3.4 | 18.385 | 1.04 | 1.07 | 58.15 | 0.4508505 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.58 | 2.51 | 1.5168 / 64.2 | element 1 |
| 2 | -400 | d2 | air |  |
| 3 | 31.479 | 2 | 1.8042 / 46.49 | element 2, asphere |
| 4 | 11.799 | 6.24 | air |  |
| 5 | -30.112 | 3.61 | 1.6968 / 55.48 | element 3 |
| 6 | 98.368 | 7.5 | 1.84666 / 23.78 | element 4 |
| 7 | -26.202 | 1.36 | air |  |
| 8 | -14.622 | 8.8 | 1.80486 / 24.74 | element 5 |
| 9 | -31.01 | d9 | air | asphere |
| 10 | 26.775 | 5.31 | 1.497 / 81.61 | element 6 |
| 11 | -102.377 | 0.2 | air |  |
| 12 | 38.205 | 3.1 | 1.497 / 81.61 | element 7 |
| 13 | 142.853 | 6.89 | air |  |
| 14 | -33.476 | 1 | 1.8061 / 40.73 | element 8 |
| 15 | 22.364 | 4.54 | 1.57135 / 52.95 | element 9 |
| 16 | -173.046 | 0.2 | air | asphere |
| 17 | 37.644 | 5.79 | 1.56732 / 42.84 | element 10 |
| 18 | -30.03 | 0.21 | air |  |
| 19 | -179.99 | 1.21 | 1.8061 / 40.73 | element 11 |
| 20 | 22.257 | 8.28 | 1.48749 / 70.45 | element 12 |
| 21 | -28.691 | d21 | air |  |
| 22 | -100 | 3 | 1.7725 / 49.62 | element 13 |
| 23 | -44 | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -5.81492 | 4.79363E-05 | -7.55225E-08 | 9.21022E-10 | -5.40044E-12 | 1.97402E-14 |
| 9 | 0 | -7.29898E-06 | -1.30531E-08 | 2.69415E-11 | -1.97182E-13 | 0 |
| 16 | 112.793 | 3.14361E-05 | 1.37294E-08 | -1.46667E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 8 in text.md |
| f_2 | focal length | position 2 | 23.9 | mm | 0.0956 | printed | Table 8 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
