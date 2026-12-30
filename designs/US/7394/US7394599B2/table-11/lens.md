# Zoom projection lens, 13 elements, 15.92 to 30.86 mm, f/2.29 to 3.3

- lens: US7394599B2/table-11
- source: US7394599B2
- example: Table 11 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.92 to 30.86
- f_number: 2.29 to 3.3
- half_field_deg: 33.02 to 18.405
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.92 to 30.86 mm at f/2.29 to 3.3. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 15.92 | 2.29 | 33.02 | 1.04 | 26.5 | 34 | 0.5026847 |
| 2 | 23.92 | 2.8 | 23.12 | 5.45 | 9.55 | 46.54 | 0.5114349 |
| 3 | 30.86 | 3.3 | 18.405 | 1.73 | 1.08 | 58.74 | 0.5045025 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.104 | 2.5 | 1.48749 / 70.45 | element 1 |
| 2 | -273.494 | d2 | air |  |
| 3 | 87.044 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 13.244 | 7.9 | air |  |
| 5 | -25.697 | 1.8 | 1.6779 / 55.52 | element 3 |
| 6 | 137.99 | 3.66 | 1.7552 / 27.53 | element 4 |
| 7 | -29.317 | 2 | air |  |
| 8 | -13.83 | 2 | 1.8042 / 46.49 | element 5 |
| 9 | -25.027 | 0.2 | air |  |
| 10 | 500 | 3.12 | 1.7859 / 43.93 | element 6 |
| 11 | -48.769 | d11 | air |  |
| 12 | 31.838 | 3.37 | 1.48749 / 70.45 | element 7 |
| 13 | 85.13 | 0.43 | air |  |
| 14 | 43.359 | 4.09 | 1.497 / 81.61 | element 8 |
| 15 | -85.268 | 11.54 | air |  |
| 16 | -25.503 | 4.16 | 1.8061 / 40.73 | element 9 |
| 17 | -106.92 | 0.26 | air | asphere |
| 18 | 39.848 | 8.1 | 1.48749 / 70.45 | element 10 |
| 19 | -23.035 | 0.2 | air |  |
| 20 | 240.431 | 1.2 | 1.7995 / 42.35 | element 11 |
| 21 | 19.372 | 8.09 | 1.48749 / 70.45 | element 12 |
| 22 | -42.767 | d22 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.62 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -33.6336 | 4.4169E-05 | -8.7891E-08 | 3.37096E-10 | -2.22272E-13 | 1.20284E-16 |
| 17 | -66.672 | 1.62859E-05 | 3.28247E-08 | -1.41765E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.92 | mm | 0.0637 | printed | Table 11 in text.md |
| f_2 | focal length | position 2 | 23.92 | mm | 0.0957 | printed | Table 11 in text.md |
| f_3 | focal length | position 3 | 30.86 | mm | 0.123 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
