# Zoom projection lens, 12 elements, 15.94 to 30.9 mm, f/2.29 to 3.34

- lens: US7545581B2/table-5
- source: US7545581B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.9
- f_number: 2.29 to 3.34
- half_field_deg: 32.985 to 18.355
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.9 mm at f/2.29 to 3.34. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d9 | d20 | d24 |
|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 32.985 | 23.51 | 34.36 | 0.4901293 |
| 2 | 23.94 | 2.85 | 23.225 | 7.99 | 48.2 | 0.4699675 |
| 3 | 30.9 | 3.34 | 18.355 | 1.04 | 60.24 | 0.4325191 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.332 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 13.009 | 5.59 | air |  |
| 3 | -49.364 | 3.01 | 1.713 / 53.93 | element 2 |
| 4 | 47.781 | 4.78 | 1.72825 / 28.31 | element 3 |
| 5 | -48.629 | 4.77 | air |  |
| 6 | -14.058 | 2.65 | 1.8042 / 46.49 | element 4 |
| 7 | -29.312 | 0.2 | air |  |
| 8 | -2968.193 | 3.07 | 1.801 / 34.97 | element 5 |
| 9 | -45.204 | d9 | air |  |
| 10 | 28.772 | 5.19 | 1.497 / 81.61 | element 6 |
| 11 | -99.253 | 0.64 | air |  |
| 12 | 58.465 | 4 | 1.48749 / 70.45 | element 7 |
| 13 | 163.578 | 8.15 | air |  |
| 14 | -27.604 | 5.47 | 1.80139 / 45.45 | element 8 |
| 15 | -104.975 | 0.2 | air | asphere |
| 16 | 37.299 | 6.99 | 1.497 / 81.61 | element 9 |
| 17 | -24.475 | 0.35 | air |  |
| 18 | -1221.832 | 1.47 | 1.7859 / 43.93 | element 10 |
| 19 | 18.953 | 7.99 | 1.48749 / 70.45 | element 11 |
| 20 | -40.424 | d20 | air |  |
| 21 | -100 | 3 | 1.7552 / 27.52 | element 12 |
| 22 | -44 | 0.63 | air |  |
| 23 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -12.1699 | 5.22988E-05 | -8.33808E-08 | 5.02291E-10 | -1.28153E-12 | 3.20922E-15 |
| 15 | -70.8172 | 1.53913E-05 | 3.6221E-08 | -3.25558E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 23.94 | mm | 0.0958 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30.9 | mm | 0.124 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
