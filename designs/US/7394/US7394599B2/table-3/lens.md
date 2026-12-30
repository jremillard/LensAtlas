# Zoom projection lens, 15 elements, 15.91 to 30.85 mm, f/2.29 to 3.08

- lens: US7394599B2/table-3
- source: US7394599B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.85
- f_number: 2.29 to 3.08
- half_field_deg: 33.03 to 18.395
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.85 mm at f/2.29 to 3.08. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.03 | 1.13 | 25.55 | 34 | 0.4928903 |
| 2 | 23.9 | 2.68 | 23.095 | 5.07 | 9.31 | 46.32 | 0.5145449 |
| 3 | 30.85 | 3.08 | 18.395 | 1.04 | 1.07 | 58.58 | 0.5004643 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 232.431 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -200.84 | d2 | air |  |
| 3 | 87.738 | 2 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 13.565 | 5.5 | air |  |
| 5 | -31.648 | 2 | 1.8042 / 46.49 | element 3 |
| 6 | 15.063 | 5.68 | 1.8061 / 33.27 | element 4 |
| 7 | -39.456 | 2.36 | air |  |
| 8 | -12.873 | 2.65 | 1.713 / 53.93 | element 5 |
| 9 | -23.58 | 0.2 | air |  |
| 10 | 241.77 | 3.72 | 1.8061 / 40.73 | element 6 |
| 11 | -30.378 | 0.7 | air |  |
| 12 | -23.363 | 1.8 | 1.71736 / 29.5 | element 7 |
| 13 | -45.27 | d13 | air |  |
| 14 | 37.327 | 4.9 | 1.497 / 81.61 | element 8 |
| 15 | -62.8 | 0.2 | air |  |
| 16 | 26.544 | 4.08 | 1.497 / 81.61 | element 9 |
| 17 | 949.899 | 3.01 | air |  |
| 18 | -50.568 | 1 | 1.7725 / 49.65 | element 10 |
| 19 | 14.59 | 5.53 | 1.51742 / 52.16 | element 11 |
| 20 | 73.098 | 2.27 | air |  |
| 21 | 31.776 | 5.6 | 1.6935 / 53.2 | element 12 |
| 22 | -42.607 | 1.5 | air | asphere |
| 23 | -160.191 | 1.35 | 1.835 / 42.98 | element 13 |
| 24 | 17.544 | 10 | 1.48749 / 70.45 | element 14 |
| 25 | -24.693 | d25 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 27 | -44 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -85.9147 | 5.94999E-05 | -2.11612E-07 | 1.80474E-09 | -9.42222E-12 | 2.91574E-14 |
| 22 | 0 | 9.66274E-06 | -4.61666E-08 | -3.29126E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 23.9 | mm | 0.0956 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 17 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
