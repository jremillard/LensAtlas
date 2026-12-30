# Zoom projection lens, 15 elements, 15.91 to 30.85 mm, f/2.29 to 3.11

- lens: US7394599B2/table-1
- source: US7394599B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.85
- f_number: 2.29 to 3.11
- half_field_deg: 33.025 to 18.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.85 mm at f/2.29 to 3.11. The last two surfaces are the cover glass of the display.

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
| 1 | 15.91 | 2.29 | 33.025 | 1.04 | 25.75 | 34 | 0.5017895 |
| 2 | 23.9 | 2.7 | 23.155 | 5.01 | 9.34 | 46.43 | 0.5122575 |
| 3 | 30.85 | 3.11 | 18.41 | 1.05 | 1.07 | 58.67 | 0.5066524 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.796 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -297.598 | d2 | air |  |
| 3 | 82.228 | 2 | 1.8047 / 40.95 | element 2, asphere |
| 4 | 14.6 | 4.91 | air |  |
| 5 | -46.694 | 1.8 | 1.8042 / 46.49 | element 3 |
| 6 | 22.716 | 5.15 | 1.69895 / 30.05 | element 4 |
| 7 | -31.102 | 2.71 | air |  |
| 8 | -13.082 | 4.48 | 1.8042 / 46.49 | element 5 |
| 9 | -29.546 | 0.2 | air |  |
| 10 | 162.756 | 4.11 | 1.7433 / 49.23 | element 6 |
| 11 | -25.9 | 0.72 | air |  |
| 12 | -21.175 | 2 | 1.51823 / 58.96 | element 7 |
| 13 | -67.454 | d13 | air |  |
| 14 | 25.745 | 5.7 | 1.497 / 81.61 | element 8 |
| 15 | -93.495 | 0.2 | air |  |
| 16 | 40.174 | 3.03 | 1.497 / 81.61 | element 9 |
| 17 | 135.625 | 7.31 | air |  |
| 18 | -29.388 | 1 | 1.8042 / 46.49 | element 10 |
| 19 | 23.426 | 4.61 | 1.60602 / 57.44 | element 11 |
| 20 | -117.124 | 0.2 | air | asphere |
| 21 | 42.562 | 5.76 | 1.58913 / 61.25 | element 12 |
| 22 | -28.377 | 0.2 | air |  |
| 23 | -104.552 | 1.2 | 1.8042 / 46.49 | element 13 |
| 24 | 21.855 | 8.5 | 1.48749 / 70.45 | element 14 |
| 25 | -27.426 | d25 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 27 | -44 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -106.452 | 6.15109E-05 | -2.48455E-07 | 1.98935E-09 | -9.76306E-12 | 2.6656E-14 |
| 20 | -35.3725 | 2.63925E-05 | 1.93794E-08 | -7.54587E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 23.9 | mm | 0.0956 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
