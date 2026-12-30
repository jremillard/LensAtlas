# Zoom projection lens, 13 elements, 15.92 to 30.85 mm, f/2.29 to 3.32

- lens: US7394599B2/table-12
- source: US7394599B2
- example: Table 12 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.92 to 30.85
- f_number: 2.29 to 3.32
- half_field_deg: 33.02 to 18.425
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.92 to 30.85 mm at f/2.29 to 3.32. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 15.92 | 2.29 | 33.02 | 1.03 | 26.2 | 34 | 0.4946899 |
| 2 | 23.93 | 2.81 | 23.13 | 5.08 | 9.47 | 46.68 | 0.495999 |
| 3 | 30.85 | 3.32 | 18.425 | 1.05 | 1.07 | 59.12 | 0.475743 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.137 | 2.5 | 1.48749 / 70.45 | element 1 |
| 2 | -303.824 | d2 | air |  |
| 3 | 71.367 | 2 | 1.81474 / 37.03 | element 2, asphere |
| 4 | 13.263 | 5.36 | air |  |
| 5 | -45.719 | 2.28 | 1.6968 / 55.48 | element 3 |
| 6 | 28.898 | 4.5 | 1.69895 / 30.05 | element 4 |
| 7 | -40.744 | 3.74 | air |  |
| 8 | -14.108 | 3.75 | 1.8061 / 40.73 | element 5 |
| 9 | -30.381 | 0.33 | air |  |
| 10 | 959.421 | 3.2 | 1.8061 / 33.27 | element 6 |
| 11 | -48.769 | d11 | air |  |
| 12 | 30.546 | 4.6 | 1.497 / 81.61 | element 7 |
| 13 | -239.684 | 0.2 | air |  |
| 14 | 81.6 | 2.77 | 1.5168 / 64.2 | element 8 |
| 15 | -405.896 | 11.64 | air |  |
| 16 | -28.442 | 2.86 | 1.81474 / 37.03 | element 9 |
| 17 | -107.758 | 2.07 | air | asphere |
| 18 | 44.66 | 7.13 | 1.497 / 81.61 | element 10 |
| 19 | -23.616 | 0.2 | air |  |
| 20 | 124.975 | 1.2 | 1.8042 / 46.49 | element 11 |
| 21 | 18.594 | 7.72 | 1.48749 / 70.45 | element 12 |
| 22 | -60.456 | d22 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.62 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -26.8838 | 4.2115E-05 | -8.26982E-08 | 3.19858E-10 | -3.19278E-13 | 1.29491E-17 |
| 17 | -54.4543 | 1.68637E-05 | 2.92463E-08 | 3.29212E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.92 | mm | 0.0637 | printed | Table 12 in text.md |
| f_2 | focal length | position 2 | 23.93 | mm | 0.0957 | printed | Table 12 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
