# Zoom projection lens, 13 elements, 15.96 to 30.88 mm, f/2.29 to 3.33

- lens: US7529034B2/table-2
- source: US7529034B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.96 to 30.88
- f_number: 2.29 to 3.33
- half_field_deg: 32.965 to 18.375
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.96 to 30.88 mm at f/2.29 to 3.33. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d9 | d11 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 15.96 | 2.29 | 32.965 | 2.86 | 27.34 | 34 | 0.508701 |
| 2 | 22.23 | 2.68 | 24.84 | 2.48 | 11.62 | 43.88 | 0.5102441 |
| 3 | 30.88 | 3.33 | 18.375 | 2.1 | 0.79 | 57.61 | 0.4809643 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.524 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 13.699 | 5.6 | air |  |
| 3 | -43.432 | 2.8 | 1.65844 / 50.84 | element 2 |
| 4 | 31.144 | 5.3 | 1.7552 / 27.53 | element 3 |
| 5 | -39.983 | 2.34 | air |  |
| 6 | -13.283 | 1.4 | 1.8042 / 46.49 | element 4 |
| 7 | -32.347 | 0.2 | air |  |
| 8 | -361.443 | 2.3 | 1.48749 / 70.45 | element 5 |
| 9 | -40.052 | d9 | air |  |
| 10 | -176.501 | 4.75 | 1.53172 / 49.84 | element 6 |
| 11 | -38.608 | d11 | air |  |
| 12 | 24.321 | 6.26 | 1.497 / 81.61 | element 7 |
| 13 | -56.82 | 0.2 | air |  |
| 14 | 84.489 | 2.98 | 1.48749 / 70.45 | element 8 |
| 15 | 231.171 | 4.14 | air |  |
| 16 | -30.838 | 4.5 | 1.8061 / 40.88 | element 9 |
| 17 | -69.969 | 4.29 | air | asphere |
| 18 | -96.792 | 6 | 1.62004 / 36.3 | element 10 |
| 19 | -25.804 | 0.2 | air |  |
| 20 | -239.591 | 2.25 | 1.801 / 34.97 | element 11 |
| 21 | 20.963 | 6.99 | 1.497 / 81.61 | element 12 |
| 22 | -36.055 | d22 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.6 | element 13 |
| 24 | -44 | 0.66 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.32148 | 4.31474E-05 | -9.97527E-08 | 1.24007E-09 | -6.98174E-12 | 2.29264E-14 |
| 17 | 5.73477 | 2.55783E-05 | 1.54207E-08 | -2.03862E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.96 | mm | 0.0638 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 22.23 | mm | 0.0889 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.88 | mm | 0.124 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
