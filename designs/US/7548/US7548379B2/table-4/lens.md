# Zoom projection lens, 12 elements, 15.94 to 30.74 mm, f/2.29 to 3.22

- lens: US7548379B2/table-4
- source: US7548379B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.74
- f_number: 2.29 to 3.22
- half_field_deg: 32.925 to 18.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.94 to 30.74 mm at f/2.29 to 3.22. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d7 | d10 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 32.925 | 1.85 | 24.8 | 34 | 0.5056085 |
| 2 | 22.12 | 2.67 | 24.76 | 1.77 | 10.63 | 43.2 | 0.4885602 |
| 3 | 30.74 | 3.22 | 18.2 | 1.71 | 0.4 | 56.1 | 0.4950756 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.053 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 15.419 | 5.97 | air |  |
| 3 | -38.444 | 2.5 | 1.8042 / 46.49 | element 2 |
| 4 | 400 | 5.39 | 1.80518 / 25.46 | element 3 |
| 5 | -36.713 | 2.18 | air |  |
| 6 | -13.559 | 1.4 | 1.835 / 42.98 | element 4 |
| 7 | -24.437 | d7 | air |  |
| 8 | 194.756 | 4.54 | 1.59551 / 39.22 | element 5 |
| 9 | -16.339 | 1.2 | 1.835 / 42.98 | element 6 |
| 10 | -32.117 | d10 | air |  |
| 11 | 23.883 | 5.86 | 1.497 / 81.61 | element 7 |
| 12 | -51.976 | 2.37 | air |  |
| 13 | 68.945 | 2 | 1.48749 / 70.45 | element 8 |
| 14 | 205.401 | 2 | air |  |
| 15 | -31.476 | 3.46 | 1.80139 / 45.45 | element 9 |
| 16 | -78.476 | 5.43 | air | asphere |
| 17 | -113.6 | 5 | 1.56732 / 42.84 | element 10 |
| 18 | -25.536 | 0.2 | air |  |
| 19 | 400 | 1.4 | 1.801 / 34.97 | element 11 |
| 20 | 19.137 | 6.81 | 1.497 / 81.61 | element 12 |
| 21 | -39.234 | d21 | air |  |
| 22 | infinity | 3 | 1.48736 / 64.84 | cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.34619 | 3.87052E-05 | -8.90771E-08 | 1.34189E-09 | -8.38428E-12 | 2.83667E-14 |
| 16 | 0.517432 | 2.39071E-05 | 1.09808E-08 | -1.41836E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 22.12 | mm | 0.0885 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 30.74 | mm | 0.123 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 11 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
