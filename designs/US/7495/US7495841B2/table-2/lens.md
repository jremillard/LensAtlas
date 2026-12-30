# Zoom projection lens, 13 elements, 15.92 to 30.69 mm, f/2.29 to 3.19

- lens: US7495841B2/table-2
- source: US7495841B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.92 to 30.69
- f_number: 2.29 to 3.19
- half_field_deg: 32.985 to 18.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.92 to 30.69 mm at f/2.29 to 3.19. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d13 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.92 | 2.29 | 32.985 | 1 | 2.1 | 23.24 | 34 | 0.5001595 |
| 2 | 22.1 | 2.64 | 24.585 | 6.04 | 1.54 | 10.7 | 42.06 | 0.489326 |
| 3 | 30.69 | 3.19 | 18.2 | 3.77 | 1 | 0.79 | 54.78 | 0.4706347 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.483 | 2.27 | 1.48749 / 70.45 | element 1 |
| 2 | -400 | d2 | air |  |
| 3 | 98.721 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 14.21 | 6.76 | air |  |
| 5 | -27.725 | 1.5 | 1.67003 / 47.19 | element 3 |
| 6 | 43.044 | 3.75 | 1.7552 / 27.53 | element 4 |
| 7 | -25.981 | 1.74 | air |  |
| 8 | -13.54 | 1.4 | 1.8042 / 46.49 | element 5 |
| 9 | -37.782 | 0.2 | air |  |
| 10 | -576.704 | 2.33 | 1.48749 / 70.45 | element 6 |
| 11 | -41.043 | d11 | air |  |
| 12 | -193.387 | 2.24 | 1.54814 / 45.82 | element 7 |
| 13 | -38.212 | d13 | air |  |
| 14 | 22.762 | 5.46 | 1.497 / 81.61 | element 8 |
| 15 | -55.147 | 0.32 | air |  |
| 16 | 122.857 | 2 | 1.48749 / 70.45 | element 9 |
| 17 | 180.172 | 5.45 | air |  |
| 18 | -23.819 | 2 | 1.8061 / 40.88 | element 10 |
| 19 | -57.913 | 3.88 | air | asphere |
| 20 | 331.465 | 4.28 | 1.58144 / 40.89 | element 11 |
| 21 | -22.564 | 0.2 | air |  |
| 22 | -193.633 | 1.4 | 1.801 / 34.97 | element 12 |
| 23 | 20.462 | 6.7 | 1.497 / 81.61 | element 13 |
| 24 | -31.335 | d24 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.53434 | 3.6124E-05 | -9.82221E-08 | 1.05387E-09 | -5.98558E-12 | 1.87008E-14 |
| 19 | 7.22063 | 3.69502E-05 | 3.36841E-08 | -7.90594E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.92 | mm | 0.0637 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 22.1 | mm | 0.0884 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.69 | mm | 0.123 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
