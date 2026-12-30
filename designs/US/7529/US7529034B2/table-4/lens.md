# Zoom projection lens, 13 elements, 15.98 to 30.93 mm, f/2.29 to 3.35

- lens: US7529034B2/table-4
- source: US7529034B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.98 to 30.93
- f_number: 2.29 to 3.35
- half_field_deg: 32.945 to 18.355
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.98 to 30.93 mm at f/2.29 to 3.35. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d7 | d10 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 15.98 | 2.29 | 32.945 | 2.29 | 28.21 | 34 | 0.4963851 |
| 2 | 22.2 | 2.68 | 24.88 | 2.54 | 12.25 | 43.78 | 0.4898186 |
| 3 | 30.93 | 3.35 | 18.355 | 2.63 | 0.79 | 57.67 | 0.4537082 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.473 | 2 | 1.81474 / 37.03 | element 1, asphere |
| 2 | 14.362 | 6.3 | air |  |
| 3 | -38.457 | 3 | 1.8042 / 46.49 | element 2 |
| 4 | 52.089 | 4.52 | 1.80518 / 25.46 | element 3 |
| 5 | -39.501 | 2.42 | air |  |
| 6 | -12.744 | 1.4 | 1.8042 / 46.49 | element 4 |
| 7 | -24.646 | d7 | air |  |
| 8 | 630.073 | 4.6 | 1.6131 / 44.36 | element 5 |
| 9 | -15.737 | 1.2 | 1.8061 / 40.92 | element 6 |
| 10 | -27.868 | d10 | air |  |
| 11 | 24.001 | 6.48 | 1.497 / 81.61 | element 7 |
| 12 | -59.38 | 0.2 | air |  |
| 13 | 55.599 | 2.1 | 1.48749 / 70.45 | element 8 |
| 14 | 120.246 | 4.8 | air |  |
| 15 | -33.053 | 4.5 | 1.80139 / 45.45 | element 9 |
| 16 | -75.538 | 4.71 | air | asphere |
| 17 | -79.537 | 5.91 | 1.60342 / 38.01 | element 10 |
| 18 | -27.558 | 0.2 | air |  |
| 19 | -513.387 | 1.4 | 1.801 / 34.97 | element 11 |
| 20 | 19.948 | 7.24 | 1.497 / 81.61 | element 12 |
| 21 | -34.468 | d21 | air |  |
| 22 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 23 | -44 | 0.66 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.66199 | 4.01051E-05 | -9.65463E-08 | 1.57726E-09 | -1.02685E-11 | 3.51916E-14 |
| 16 | 4.61791 | 2.41819E-05 | 1.00152E-08 | -5.2897E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.98 | mm | 0.0639 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 22.2 | mm | 0.0888 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 30.93 | mm | 0.124 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 11 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
