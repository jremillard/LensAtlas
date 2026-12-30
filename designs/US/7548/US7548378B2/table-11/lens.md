# Zoom projection lens, 13 elements, 15.97 to 30.91 mm, f/2.29 to 3.37

- lens: US7548378B2/table-11
- source: US7548378B2
- example: Table 11 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.97 to 30.91
- f_number: 2.29 to 3.37
- half_field_deg: 32.96 to 18.33
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.97 to 30.91 mm at f/2.29 to 3.37. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.97 | 2.29 | 32.96 | 1.09 | 2.42 | 26.96 | 34 | 0.5883912 |
| 2 | 22.25 | 2.65 | 24.625 | 6.6 | 2.6 | 12.32 | 42.94 | 0.7128256 |
| 3 | 30.91 | 3.37 | 18.33 | 4.1 | 2.6 | 0.79 | 56.98 | 0.9621317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.312 | 2.2 | 1.48749 / 70.45 | element 1 |
| 2 | -1648.705 | d2 | air |  |
| 3 | 65.167 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 13.684 | 6.1 | air |  |
| 5 | -25.633 | 6.5 | 1.62299 / 58.11 | element 3 |
| 6 | 111.352 | 2.55 | 1.80518 / 25.46 | element 4 |
| 7 | -46.875 | 2.65 | air |  |
| 8 | -13.013 | 1.4 | 1.8042 / 46.49 | element 5 |
| 9 | -21.682 | d9 | air |  |
| 10 | -5042.333 | 2.77 | 1.53172 / 48.84 | element 6 |
| 11 | -31.839 | d11 | air |  |
| 12 | 23.051 | 6.26 | 1.497 / 81.61 | element 7 |
| 13 | -61.15 | 0.31 | air |  |
| 14 | 217.442 | 2 | 1.497 / 81.61 | element 8 |
| 15 | infinity | 6.1 | air |  |
| 16 | -27.718 | 2 | 1.80139 / 45.45 | element 9 |
| 17 | -63.654 | 6.39 | air | asphere |
| 18 | -103.256 | 3.62 | 1.51823 / 58.96 | element 10 |
| 19 | -23.716 | 0.26 | air |  |
| 20 | 685.905 | 1.4 | 1.801 / 34.97 | element 11 |
| 21 | 21.666 | 6.93 | 1.48749 / 70.45 | element 12 |
| 22 | -34.192 | d22 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.6 | element 13 |
| 24 | -44 | 0.66 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.366799 | 3.57742E-05 | -9.69716E-08 | 1.22464E-09 | -7.21516E-12 | 2.26144E-14 |
| 17 | 5.82752 | 2.98274E-05 | 2.40517E-08 | -3.05005E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.97 | mm | 0.13 | printed | Table 11 in text.md |
| f_2 | focal length | position 2 | 22.25 | mm | 0.17 | printed | Table 11 in text.md |
| f_3 | focal length | position 3 | 30.91 | mm | 0.21 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the table are 0.6 to 0.7 % shorter than printed, and the image moves by 0.4
  mm over the zoom range. One number is probably misprinted, perhaps the radius of surface 3 (62.6
  would fit), but the text does not prove which.
- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
