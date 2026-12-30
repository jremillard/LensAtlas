# Zoom projection lens, 14 elements, 15.93 to 30.76 mm, f/2.29 to 3.15

- lens: US7495842B2/table-2
- source: US7495842B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.93 to 30.76
- f_number: 2.29 to 3.15
- half_field_deg: 32.97 to 18.175
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.93 to 30.76 mm at f/2.29 to 3.15. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d13 | d25 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 15.93 | 2.29 | 32.97 | 1.02 | 25.28 | 34 | 0.4835482 |
| 2 | 23.91 | 2.77 | 23.07 | 5.24 | 8.02 | 47.03 | 0.4845589 |
| 3 | 30.76 | 3.15 | 18.175 | 1.87 | 1.07 | 57.35 | 0.4715205 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.939 | 2 | 1.713 / 53.93 | element 1 |
| 2 | 50 | d2 | air |  |
| 3 | 61.853 | 2.54 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 15.065 | 5.34 | air |  |
| 5 | -36.392 | 8.05 | 1.7725 / 49.65 | element 3 |
| 6 | 96.497 | 3.69 | 1.72342 / 37.99 | element 4 |
| 7 | -32.833 | 2.08 | air |  |
| 8 | -14.251 | 2 | 1.7725 / 49.65 | element 5 |
| 9 | -31.192 | 0.2 | air |  |
| 10 | 266.513 | 4.55 | 1.70154 / 41.15 | element 6 |
| 11 | -21.367 | 0.72 | air |  |
| 12 | -19.951 | 2 | 1.6968 / 55.48 | element 7 |
| 13 | -45.206 | d13 | air |  |
| 14 | 30.009 | 4.79 | 1.497 / 81.61 | element 8 |
| 15 | -251.076 | 0.2 | air |  |
| 16 | 28.787 | 4.5 | 1.48749 / 70.45 | element 9 |
| 17 | -517.469 | 5.01 | air |  |
| 18 | -41.735 | 1 | 1.8042 / 46.49 | element 10 |
| 19 | 17.162 | 5.92 | 1.5176 / 63.5 | element 11 |
| 20 | -118.068 | 0.3 | air | asphere |
| 21 | 29.562 | 6.96 | 1.51823 / 58.96 | element 12 |
| 22 | -26.876 | 0.2 | air |  |
| 23 | -530.464 | 1.2 | 1.8042 / 46.49 | element 13 |
| 24 | 16.748 | 7.13 | 1.48749 / 70.45 | element 14 |
| 25 | -43.293 | d25 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -54.6543 | 6.81597E-05 | -2.47163E-07 | 1.98221E-09 | -9.10846E-12 | 2.40978E-14 |
| 20 | -162.566 | 1.10932E-05 | 5.15512E-08 | -1.32843E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.93 | mm | 0.0637 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 23.91 | mm | 0.0956 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.76 | mm | 0.123 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 17 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
