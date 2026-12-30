# Zoom projection lens, 14 elements, 15.92 to 30.85 mm, f/2.29 to 3.31

- lens: US7394599B2/table-9
- source: US7394599B2
- example: Table 9 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.92 to 30.85
- f_number: 2.29 to 3.31
- half_field_deg: 33.015 to 18.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.92 to 30.85 mm at f/2.29 to 3.31. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 15.92 | 2.29 | 33.015 | 1.04 | 26.03 | 34 | 0.4898306 |
| 2 | 23.94 | 2.8 | 23.085 | 5.05 | 9.4 | 46.61 | 0.4967826 |
| 3 | 30.85 | 3.31 | 18.41 | 1.05 | 1.07 | 58.95 | 0.4900218 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.593 | 2.55 | 1.48749 / 70.45 | element 1 |
| 2 | -211.28 | d2 | air |  |
| 3 | 51.147 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 13.298 | 5.17 | air |  |
| 5 | -50.472 | 2.31 | 1.7725 / 49.65 | element 3 |
| 6 | 32.189 | 8.53 | 1.80518 / 25.46 | element 4 |
| 7 | -56.316 | 2.54 | air |  |
| 8 | -14.688 | 5.53 | 1.7725 / 49.65 | element 5 |
| 9 | -33.957 | 0.2 | air |  |
| 10 | 347.087 | 2.73 | 1.6968 / 55.48 | element 6 |
| 11 | -58.189 | d11 | air |  |
| 12 | 22.82 | 6.03 | 1.48749 / 70.45 | element 7 |
| 13 | -113.138 | 0.97 | air |  |
| 14 | 37.475 | 4.03 | 1.497 / 81.61 | element 8 |
| 15 | -105.204 | 2.71 | air |  |
| 16 | -41.182 | 1.2 | 1.7859 / 43.93 | element 9 |
| 17 | 29.601 | 3.54 | 1.51633 / 64.06 | element 10 |
| 18 | -133.897 | 5.6 | air | asphere |
| 19 | -89.498 | 1.2 | 1.8042 / 46.49 | element 11 |
| 20 | 29.828 | 5.98 | 1.48749 / 70.45 | element 12 |
| 21 | -29.634 | 0.2 | air |  |
| 22 | -1146.189 | 4.32 | 1.497 / 81.61 | element 13 |
| 23 | -29.596 | d23 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -14.0134 | 4.06071E-05 | -8.21033E-08 | 4.92241E-10 | -1.61981E-12 | 3.55796E-15 |
| 18 | -32.3592 | 3.59131E-05 | 1.4249E-08 | 5.85171E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.92 | mm | 0.0637 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 23.94 | mm | 0.0958 | printed | Table 9 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
