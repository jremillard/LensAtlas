# Zoom projection lens, 11 elements, 15.91 to 30.76 mm, f/2.29 to 3.4

- lens: US7619831B2/table-3
- source: US7619831B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.76
- f_number: 2.29 to 3.4
- half_field_deg: 32.89 to 18.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 11 elements and 3 aspheric surfaces. The focal length is
15.91 to 30.76 mm at f/2.29 to 3.4. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d7 | d19 | d21 |
|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 32.89 | 23.99 | 34 | 0.4909123 |
| 2 | 23.88 | 2.73 | 23 | 8.14 | 46.86 | 0.4782786 |
| 3 | 30.76 | 3.4 | 18.15 | 1.05 | 58.04 | 0.4601498 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.935 | 2.07 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 12.121 | 6.98 | air |  |
| 3 | -32.588 | 6 | 1.8061 / 33.27 | element 2 |
| 4 | 16.418 | 11.18 | 1.72825 / 28.31 | element 3 |
| 5 | -24.371 | 1.46 | air |  |
| 6 | -14.286 | 3.5 | 1.80139 / 45.45 | element 4 |
| 7 | -23.535 | d7 | air | asphere |
| 8 | 29.768 | 6.09 | 1.48749 / 70.45 | element 5 |
| 9 | -165.075 | 0.2 | air |  |
| 10 | 33.699 | 4.08 | 1.497 / 81.61 | element 6 |
| 11 | -655.349 | 4.22 | air |  |
| 12 | -43.486 | 2.73 | 1.7725 / 49.65 | element 7 |
| 13 | 19.416 | 5.36 | 1.5067 / 70.5 | element 8 |
| 14 | -160.686 | 0.2 | air | asphere |
| 15 | 34.3 | 8.05 | 1.48749 / 70.45 | element 9 |
| 16 | -27.333 | 0.86 | air |  |
| 17 | 297.392 | 1.2 | 1.8042 / 46.49 | element 10 |
| 18 | 19.83 | 7.57 | 1.48749 / 70.45 | element 11 |
| 19 | -50.107 | d19 | air |  |
| 20 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.9661 | 5.6879E-05 | -6.0389E-08 | 1.0512E-09 | -6.1141E-12 | 2.388E-14 |
| 7 | 0 | -1.0751E-05 | -3.3272E-08 | 5.4936E-11 | -6.034E-13 | 0 |
| 14 | 108.88 | 2.6858E-05 | 1.3148E-08 | 2.3994E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 23.88 | mm | 0.0955 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 30.76 | mm | 0.123 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 8 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
