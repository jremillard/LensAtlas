# Zoom projection lens, 14 elements, 15.92 to 30.86 mm, f/2.29 to 3.32

- lens: US7394599B2/table-10
- source: US7394599B2
- example: Table 10 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.92 to 30.86
- f_number: 2.29 to 3.32
- half_field_deg: 33.015 to 18.415
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.92 to 30.86 mm at f/2.29 to 3.32. The last two surfaces are the cover glass of the display.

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
| 1 | 15.92 | 2.29 | 33.015 | 1.56 | 25.59 | 34 | 0.5048831 |
| 2 | 23.93 | 2.81 | 23.105 | 5.25 | 9.24 | 46.66 | 0.5111846 |
| 3 | 30.86 | 3.32 | 18.415 | 1.04 | 1.07 | 59.05 | 0.504038 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.62 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -214.755 | d2 | air |  |
| 3 | 51.144 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 13.108 | 5.35 | air |  |
| 5 | -43.586 | 2.49 | 1.7725 / 49.65 | element 3 |
| 6 | 42.95 | 8.61 | 1.80518 / 25.46 | element 4 |
| 7 | -46.865 | 2.16 | air |  |
| 8 | -15.01 | 4.93 | 1.8042 / 46.49 | element 5 |
| 9 | -35.395 | 0.2 | air |  |
| 10 | 324.928 | 2.83 | 1.67003 / 47.19 | element 6 |
| 11 | -51.898 | d11 | air |  |
| 12 | 22.058 | 6.2 | 1.497 / 81.61 | element 7 |
| 13 | -106.095 | 0.2 | air |  |
| 14 | 45.63 | 3.57 | 1.48749 / 70.45 | element 8 |
| 15 | -163.52 | 3.43 | air |  |
| 16 | -41.8 | 1.2 | 1.8042 / 46.49 | element 9 |
| 17 | 43.335 | 3.09 | 1.51633 / 64.06 | element 10 |
| 18 | -111.475 | 5.76 | air | asphere |
| 19 | -118.589 | 1.2 | 1.8061 / 40.73 | element 11 |
| 20 | 28.912 | 6.12 | 1.48749 / 70.45 | element 12 |
| 21 | -29.096 | 0.2 | air |  |
| 22 | -250.5 | 4.08 | 1.497 / 81.61 | element 13 |
| 23 | -29.878 | d23 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -13.0414 | 4.07372E-05 | -8.49576E-08 | 5.34789E-10 | -1.83531E-12 | 3.9002E-15 |
| 18 | -50.317 | 3.76578E-05 | 2.84924E-08 | 8.07136E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.92 | mm | 0.0637 | printed | Table 10 in text.md |
| f_2 | focal length | position 2 | 23.93 | mm | 0.0957 | printed | Table 10 in text.md |
| f_3 | focal length | position 3 | 30.86 | mm | 0.123 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
