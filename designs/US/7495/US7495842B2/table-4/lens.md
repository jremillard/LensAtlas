# Zoom projection lens, 12 elements, 15.89 to 30.71 mm, f/2.29 to 3.4

- lens: US7495842B2/table-4
- source: US7495842B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.89 to 30.71
- f_number: 2.29 to 3.4
- half_field_deg: 32.97 to 18.195
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 3 aspheric surfaces. The focal length is
15.89 to 30.71 mm at f/2.29 to 3.4. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d9 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.89 | 2.29 | 32.97 | 1.04 | 24.21 | 34 | 0.4941502 |
| 2 | 23.85 | 2.7 | 22.95 | 4.75 | 8.74 | 45.76 | 0.4843846 |
| 3 | 30.71 | 3.4 | 18.195 | 1.03 | 1.06 | 57.15 | 0.4788924 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.594 | 2.54 | 1.48749 / 70.45 | element 1 |
| 2 | -499.017 | d2 | air |  |
| 3 | 30.039 | 2 | 1.80139 / 45.45 | element 2, asphere |
| 4 | 12.514 | 6.2 | air |  |
| 5 | -29.641 | 6.99 | 1.801 / 34.97 | element 3 |
| 6 | 24.636 | 11.43 | 1.7552 / 27.52 | element 4 |
| 7 | -28.577 | 1.53 | air |  |
| 8 | -14.973 | 3.5 | 1.80139 / 45.45 | element 5 |
| 9 | -23.624 | d9 | air | asphere |
| 10 | 29.684 | 4.91 | 1.48749 / 70.45 | element 6 |
| 11 | -113.199 | 0.2 | air |  |
| 12 | 37.486 | 3.78 | 1.497 / 81.61 | element 7 |
| 13 | -363.941 | 3.55 | air |  |
| 14 | -40.014 | 4.44 | 1.7725 / 49.65 | element 8 |
| 15 | 22.765 | 4.79 | 1.5067 / 70.5 | element 9 |
| 16 | -167.955 | 0.2 | air | asphere |
| 17 | 35.39 | 6.79 | 1.48749 / 70.45 | element 10 |
| 18 | -26.441 | 1.19 | air |  |
| 19 | 979.708 | 1.2 | 1.8042 / 46.49 | element 11 |
| 20 | 19.704 | 7.71 | 1.48749 / 70.45 | element 12 |
| 21 | -45.079 | d21 | air |  |
| 22 | infinity | 3 | 1.48736 / 64.84 | cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -5.3702 | 4.32741E-05 | -6.68948E-08 | 6.87975E-10 | -3.55397E-12 | 1.18517E-14 |
| 9 | 0 | -8.05874E-06 | -2.48952E-08 | 5.0812E-11 | -4.41644E-13 | 0 |
| 16 | 114.638 | 2.88199E-05 | 1.66005E-08 | 4.17357E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.89 | mm | 0.0636 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 23.85 | mm | 0.0954 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 30.71 | mm | 0.123 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
