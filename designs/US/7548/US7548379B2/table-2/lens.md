# Zoom projection lens, 12 elements, 15.93 to 30.69 mm, f/2.29 to 3.23

- lens: US7548379B2/table-2
- source: US7548379B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.93 to 30.69
- f_number: 2.29 to 3.23
- half_field_deg: 32.975 to 18.23
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.93 to 30.69 mm at f/2.29 to 3.23. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d9 | d11 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 15.93 | 2.29 | 32.975 | 1.97 | 24.62 | 34 | 0.496823 |
| 2 | 22.14 | 2.68 | 24.745 | 1.97 | 10.73 | 42.98 | 0.5007328 |
| 3 | 30.69 | 3.23 | 18.23 | 1.97 | 0.79 | 55.44 | 0.4971983 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.809 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 14.423 | 6.94 | air |  |
| 3 | -34.931 | 2.16 | 1.67003 / 47.19 | element 2 |
| 4 | 52.351 | 3.58 | 1.7552 / 27.53 | element 3 |
| 5 | -26.816 | 1.7 | air |  |
| 6 | -14.038 | 1.4 | 1.8042 / 46.49 | element 4 |
| 7 | -38.784 | 0.2 | air |  |
| 8 | 691.36 | 1.98 | 1.48749 / 70.45 | element 5 |
| 9 | -73.219 | d9 | air |  |
| 10 | -572.822 | 2.18 | 1.54814 / 45.82 | element 6 |
| 11 | -44.471 | d11 | air |  |
| 12 | 21.701 | 5.76 | 1.497 / 81.61 | element 7 |
| 13 | -58.785 | 0.39 | air |  |
| 14 | 152.018 | 2 | 1.48749 / 70.45 | element 8 |
| 15 | 377.887 | 5.3 | air |  |
| 16 | -24.53 | 2 | 1.8061 / 40.88 | element 9 |
| 17 | -55.887 | 3.99 | air | asphere |
| 18 | 9402.447 | 4.31 | 1.58144 / 40.89 | element 10 |
| 19 | -21.416 | 0.2 | air |  |
| 20 | -126.625 | 1.4 | 1.801 / 34.97 | element 11 |
| 21 | 20.858 | 6.53 | 1.497 / 81.61 | element 12 |
| 22 | -32.323 | d22 | air |  |
| 23 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3.03412 | 3.78209E-05 | -8.27873E-08 | 9.99271E-10 | -5.54306E-12 | 1.8329E-14 |
| 17 | 6.39423 | 4.08044E-05 | 5.10605E-08 | -9.70511E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.93 | mm | 0.0637 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 22.14 | mm | 0.0886 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.69 | mm | 0.123 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
