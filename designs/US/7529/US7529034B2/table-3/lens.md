# Zoom projection lens, 12 elements, 15.97 to 30.92 mm, f/2.29 to 3.37

- lens: US7529034B2/table-3
- source: US7529034B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.97 to 30.92
- f_number: 2.29 to 3.37
- half_field_deg: 32.945 to 18.34
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.97 to 30.92 mm at f/2.29 to 3.37. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d7 | d9 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 15.97 | 2.29 | 32.945 | 2.3 | 28.25 | 34 | 0.4949302 |
| 2 | 22.22 | 2.69 | 24.825 | 2.41 | 12.26 | 43.82 | 0.4836106 |
| 3 | 30.92 | 3.37 | 18.34 | 2.38 | 1 | 57.62 | 0.4650598 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.449 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 13.821 | 6.04 | air |  |
| 3 | -31.894 | 6.5 | 1.741 / 52.59 | element 2 |
| 4 | 23.531 | 4.45 | 1.8061 / 33.27 | element 3 |
| 5 | -47.089 | 2.55 | air |  |
| 6 | -13.192 | 1.4 | 1.8042 / 46.49 | element 4 |
| 7 | -22.765 | d7 | air |  |
| 8 | 1544.698 | 5.22 | 1.51742 / 52.15 | element 5 |
| 9 | -35.378 | d9 | air |  |
| 10 | 22.982 | 6.92 | 1.497 / 81.61 | element 6 |
| 11 | -54.549 | 0.22 | air |  |
| 12 | 68.351 | 1.85 | 1.497 / 81.61 | element 7 |
| 13 | 117.898 | 4.76 | air |  |
| 14 | -29.363 | 4 | 1.8061 / 40.71 | element 8 |
| 15 | -76.217 | 5.76 | air | asphere |
| 16 | -159.978 | 3.96 | 1.51742 / 52.15 | element 9 |
| 17 | -23.848 | 0.2 | air |  |
| 18 | -1133.24 | 1.4 | 1.8061 / 40.73 | element 10 |
| 19 | 20.009 | 6.96 | 1.497 / 81.61 | element 11 |
| 20 | -40.383 | d20 | air |  |
| 21 | -100 | 3 | 1.7725 / 49.6 | element 12 |
| 22 | -44 | 0.66 | air |  |
| 23 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.747675 | 3.60168E-05 | -8.5436E-08 | 1.58893E-09 | -1.0379E-11 | 3.56633E-14 |
| 15 | 5.17581 | 2.64595E-05 | 2.12429E-08 | -1.72371E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.97 | mm | 0.0639 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 22.22 | mm | 0.0889 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 30.92 | mm | 0.124 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field at the wide end is printed as 85.89 degrees. The focal length and the sister tables
  show that 65.89 is meant.
- Surface 11 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
