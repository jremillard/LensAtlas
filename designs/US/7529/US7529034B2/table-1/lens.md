# Zoom projection lens, 13 elements, 15.93 to 30.83 mm, f/2.29 to 3.3

- lens: US7529034B2/table-1
- source: US7529034B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.93 to 30.83
- f_number: 2.29 to 3.3
- half_field_deg: 33.025 to 18.425
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.93 to 30.83 mm at f/2.29 to 3.3. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d9 | d13 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 15.93 | 2.29 | 33.025 | 5.64 | 26.76 | 34 | 0.500185 |
| 2 | 22.17 | 2.71 | 24.93 | 4.43 | 11.7 | 44.22 | 0.4823099 |
| 3 | 30.83 | 3.3 | 18.425 | 3.65 | 0.79 | 58.4 | 0.469487 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.34 | 2 | 1.8061 / 40.71 | element 1, asphere |
| 2 | 14.592 | 5.72 | air |  |
| 3 | -33.047 | 1.4 | 1.8042 / 46.49 | element 2 |
| 4 | 32.402 | 6.2 | 1.54814 / 45.82 | element 3 |
| 5 | -16.366 | 0.8 | air |  |
| 6 | -14.076 | 1.41 | 1.8042 / 46.49 | element 4 |
| 7 | -46.537 | 0.2 | air |  |
| 8 | 723.466 | 3.1 | 1.84666 / 23.78 | element 5 |
| 9 | -36.35 | d9 | air |  |
| 10 | -15.385 | 1.4 | 1.8042 / 46.49 | element 6 |
| 11 | -23.228 | 0.2 | air |  |
| 12 | -186.658 | 3.03 | 1.48749 / 70.45 | element 7 |
| 13 | -29.045 | d13 | air |  |
| 14 | 28.336 | 5.52 | 1.56907 / 71.3 | element 8 |
| 15 | -66.907 | 8.99 | air |  |
| 16 | -31.9 | 2 | 1.80486 / 24.74 | element 9 |
| 17 | -60.7 | 8.89 | air | asphere |
| 18 | -255.461 | 3.38 | 1.69895 / 30.05 | element 10 |
| 19 | -30.513 | 0.21 | air |  |
| 20 | 333.183 | 1.22 | 1.8061 / 33.27 | element 11 |
| 21 | 18.506 | 6.65 | 1.497 / 81.61 | element 12 |
| 22 | -55.155 | d22 | air |  |
| 23 | -100 | 3 | 1.8061 / 33.27 | element 13 |
| 24 | -44 | 0.66 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.790723 | 3.97214E-05 | -8.79892E-08 | 1.39367E-09 | -8.90309E-12 | 3.06751E-14 |
| 17 | 0 | 1.87114E-05 | 9.86568E-09 | -6.26827E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.93 | mm | 0.0637 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 22.17 | mm | 0.0887 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30.83 | mm | 0.123 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
