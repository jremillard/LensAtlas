# Zoom projection lens, 15 elements, 15.91 to 30.83 mm, f/2.29 to 3.1

- lens: US7394599B2/table-4
- source: US7394599B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.83
- f_number: 2.29 to 3.1
- half_field_deg: 33.03 to 18.415
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.83 mm at f/2.29 to 3.1. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.03 | 1 | 25.38 | 34 | 0.5441816 |
| 2 | 23.91 | 2.68 | 23.09 | 5.14 | 9.38 | 45.85 | 0.5647265 |
| 3 | 30.83 | 3.1 | 18.415 | 1.4 | 1.1 | 57.88 | 0.5386613 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.31 | 2.76 | 1.48749 / 70.45 | element 1 |
| 2 | -264 | d2 | air |  |
| 3 | 68.966 | 2 | 1.8047 / 40.95 | element 2, asphere |
| 4 | 14.488 | 5.1 | air |  |
| 5 | -32.15 | 1.53 | 1.835 / 42.98 | element 3 |
| 6 | 32.15 | 7.49 | 1.7552 / 27.52 | element 4 |
| 7 | -32.15 | 2.14 | air |  |
| 8 | -13.385 | 3 | 1.72 / 50.34 | element 5 |
| 9 | -27.39 | 0.2 | air |  |
| 10 | 140 | 4.14 | 1.6779 / 55.52 | element 6 |
| 11 | -28.152 | 0.79 | air |  |
| 12 | -21.33 | 1.95 | 1.497 / 81.61 | element 7 |
| 13 | -55 | d13 | air |  |
| 14 | 26.92 | 5.68 | 1.497 / 81.61 | element 8 |
| 15 | -76.56 | 0.24 | air |  |
| 16 | 38.8 | 2.68 | 1.497 / 81.61 | element 9 |
| 17 | 103.1 | 7.21 | air |  |
| 18 | -27.05 | 1 | 1.7995 / 42.34 | element 10 |
| 19 | 27.05 | 4.56 | 1.60602 / 57.44 | element 11 |
| 20 | -82.636 | 0.2 | air | asphere |
| 21 | 50.5 | 5.76 | 1.67003 / 47.2 | element 12 |
| 22 | -27.2 | 0.2 | air |  |
| 23 | -91.55 | 1.2 | 1.835 / 42.98 | element 13 |
| 24 | 21.537 | 8.06 | 1.48749 / 70.45 | element 14 |
| 25 | -28.64 | d25 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 27 | -44 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -121.542 | 7.69843E-05 | -4.46311E-07 | 3.71972E-09 | -1.83563E-11 | 4.76628E-14 |
| 20 | -41.828 | 1.96789E-05 | 3.97458E-08 | -1.00206E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 23.91 | mm | 0.0956 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 30.83 | mm | 0.123 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field at the wide end is printed as 6.06 degrees. A digit is lost; the sister tables have
  66.06 for the same focal length.
- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
