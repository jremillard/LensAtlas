# Zoom projection lens, 17 elements, 15.93 to 30.84 mm, f/2.29 to 3.24

- lens: US7548378B2/table-15
- source: US7548378B2
- example: Table 15 in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.93 to 30.84
- f_number: 2.29 to 3.24
- half_field_deg: 33.005 to 18.36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 17 elements and 1 aspheric surface. The focal length is 15.93
to 30.84 mm at f/2.29 to 3.24. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.93 | 2.29 | 33.005 | 1.19 | 7.16 | 22.88 | 34 | 0.4751248 |
| 2 | 22.22 | 2.66 | 24.615 | 6.6 | 4.43 | 10.84 | 43.36 | 0.4696663 |
| 3 | 30.84 | 3.24 | 18.36 | 4.08 | 2.71 | 0.79 | 57.65 | 0.4472009 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.478 | 2.2 | 1.5168 / 64.2 | element 1 |
| 2 | -451.898 | d2 | air |  |
| 3 | 71.46 | 2 | 1.80139 / 45.45 | element 2, asphere |
| 4 | 13.214 | 7.54 | air |  |
| 5 | -21.596 | 1 | 1.834 / 37.35 | element 3 |
| 6 | 186.207 | 4 | 1.72825 / 28.31 | element 4 |
| 7 | -17.989 | 1.23 | air |  |
| 8 | -13.088 | 1.4 | 1.8045 / 39.63 | element 5 |
| 9 | -31.424 | 0.2 | air |  |
| 10 | -349.709 | 2.47 | 1.69895 / 30.05 | element 6 |
| 11 | -36.638 | d11 | air |  |
| 12 | -23.72 | 1.4 | 1.51742 / 52.15 | element 7 |
| 13 | -27.149 | 0.2 | air |  |
| 14 | 321.072 | 2.13 | 1.48749 / 70.45 | element 8 |
| 15 | -72.689 | d15 | air |  |
| 16 | 403.587 | 3.59 | 1.5924 / 68.3 | element 9 |
| 17 | -39.72 | 0.2 | air |  |
| 18 | 34.188 | 5.79 | 1.497 / 81.61 | element 10 |
| 19 | -28.551 | 1.4 | 1.7725 / 49.65 | element 11 |
| 20 | -106.549 | 3.63 | air |  |
| 21 | -38.152 | 1.4 | 1.713 / 53.93 | element 12 |
| 22 | -99.175 | 10.04 | air |  |
| 23 | -125.257 | 2.93 | 1.6727 / 32.17 | element 13 |
| 24 | -31.916 | 0.2 | air |  |
| 25 | 110.804 | 1.4 | 2.0816 / 30.38 | element 14 |
| 26 | 20.444 | 5.3 | 1.48749 / 70.45 | element 15 |
| 27 | -83.213 | 0.2 | air |  |
| 28 | 74.782 | 2.24 | 1.7859 / 43.93 | element 16 |
| 29 | -494.398 | d29 | air |  |
| 30 | -100 | 3 | 1.7725 / 49.6 | element 17 |
| 31 | -44 | 0.66 | air |  |
| 32 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -5.26706 | 3.92529E-05 | -1.06928E-07 | 1.2192E-09 | -7.41996E-12 | 2.42702E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.93 | mm | 0.0637 | printed | Table 15 in text.md |
| f_2 | focal length | position 2 | 22.22 | mm | 0.0889 | printed | Table 15 in text.md |
| f_3 | focal length | position 3 | 30.84 | mm | 0.123 | printed | Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
