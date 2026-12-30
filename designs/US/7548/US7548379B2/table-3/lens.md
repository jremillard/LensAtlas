# Zoom projection lens, 11 elements, 15.95 to 30.74 mm, f/2.29 to 3.23

- lens: US7548379B2/table-3
- source: US7548379B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.95 to 30.74
- f_number: 2.29 to 3.23
- half_field_deg: 32.95 to 18.195
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 11 elements and 2 aspheric surfaces. The focal length is
15.95 to 30.74 mm at f/2.29 to 3.23. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d7 | d9 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 15.95 | 2.29 | 32.95 | 1.09 | 24.45 | 34 | 0.5088446 |
| 2 | 22.14 | 2.68 | 24.73 | 1.22 | 10.69 | 43.01 | 0.4850549 |
| 3 | 30.74 | 3.23 | 18.195 | 1.28 | 0.79 | 55.6 | 0.4894594 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.869 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 14.44 | 6.85 | air |  |
| 3 | -35.563 | 4.5 | 1.6968 / 55.48 | element 2 |
| 4 | 44.248 | 3.7 | 1.7552 / 27.53 | element 3 |
| 5 | -45.293 | 2.52 | air |  |
| 6 | -13.151 | 1.4 | 1.8042 / 46.49 | element 4 |
| 7 | -24.32 | d7 | air |  |
| 8 | -914.626 | 2.92 | 1.51742 / 52.15 | element 5 |
| 9 | -28.292 | d9 | air |  |
| 10 | 21.496 | 6 | 1.497 / 81.61 | element 6 |
| 11 | -57.831 | 1 | air |  |
| 12 | 151.81 | 1.8 | 1.497 / 81.61 | element 7 |
| 13 | 848.464 | 4.14 | air |  |
| 14 | -27.213 | 1.8 | 1.80139 / 45.45 | element 8 |
| 15 | -59.437 | 4.5 | air | asphere |
| 16 | -342.807 | 3.94 | 1.54072 / 47.2 | element 9 |
| 17 | -22.322 | 0.2 | air |  |
| 18 | -138.444 | 1.4 | 1.801 / 34.97 | element 10 |
| 19 | 20.809 | 6.74 | 1.48749 / 70.45 | element 11 |
| 20 | -29.356 | d20 | air |  |
| 21 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.17885 | 3.69525E-05 | -5.88725E-08 | 8.80553E-10 | -4.85018E-12 | 1.57448E-14 |
| 15 | -0.305301 | 3.47956E-05 | 3.64227E-08 | -8.13802E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.95 | mm | 0.0638 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 22.14 | mm | 0.0886 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 30.74 | mm | 0.123 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
