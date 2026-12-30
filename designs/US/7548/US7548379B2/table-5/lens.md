# Zoom projection lens, 15 elements, 15.9 to 30.69 mm, f/2.29 to 3.24

- lens: US7548379B2/table-5
- source: US7548379B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.9 to 30.69
- f_number: 2.29 to 3.24
- half_field_deg: 33.01 to 18.235
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 1 aspheric surface. The focal length is 15.9
to 30.69 mm at f/2.29 to 3.24. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d9 | d13 | d27 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 15.9 | 2.29 | 33.01 | 7.13 | 24.32 | 34 | 0.4819028 |
| 2 | 22.09 | 2.68 | 24.81 | 4.96 | 10.92 | 43.82 | 0.4782568 |
| 3 | 30.69 | 3.24 | 18.235 | 3.82 | 0.8 | 57.57 | 0.4682579 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.024 | 2 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 16.024 | 5.53 | air |  |
| 3 | -31.419 | 1 | 2.0816 / 30.38 | element 2 |
| 4 | 25.661 | 6.28 | 1.71736 / 29.5 | element 3 |
| 5 | -17.351 | 1.03 | air |  |
| 6 | -14.953 | 1.4 | 1.8042 / 46.49 | element 4 |
| 7 | -45.146 | 0.2 | air |  |
| 8 | 174.794 | 2.99 | 1.7495 / 35.04 | element 5 |
| 9 | -39.411 | d9 | air |  |
| 10 | -15.385 | 1.4 | 1.497 / 81.61 | element 6 |
| 11 | -23.499 | 0.21 | air |  |
| 12 | 1139.343 | 2.23 | 1.54814 / 45.82 | element 7 |
| 13 | -63.765 | d13 | air |  |
| 14 | infinity | 3.78 | 1.5924 / 68.3 | element 8 |
| 15 | -34.967 | 0.2 | air |  |
| 16 | 35.019 | 6.09 | 1.497 / 81.61 | element 9 |
| 17 | -26.522 | 1.42 | 1.7859 / 43.93 | element 10 |
| 18 | -106.294 | 3.5 | air |  |
| 19 | -35.577 | 1.41 | 1.8042 / 46.49 | element 11 |
| 20 | -74.957 | 7.95 | air |  |
| 21 | -117.841 | 3.01 | 1.68893 / 31.16 | element 12 |
| 22 | -31.772 | 4.65 | air |  |
| 23 | 94.69 | 1.67 | 2.0816 / 30.38 | element 13 |
| 24 | 20.469 | 5.25 | 1.497 / 81.61 | element 14 |
| 25 | -82.001 | 0.2 | air |  |
| 26 | 64.86 | 2.27 | 1.72342 / 37.99 | element 15 |
| 27 | infinity | d27 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -6.26102 | 4.19912E-05 | -7.35083E-08 | 1.1376E-09 | -6.73385E-12 | 2.35384E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.9 | mm | 0.0636 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 22.09 | mm | 0.0884 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30.69 | mm | 0.123 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
