# Zoom projection lens, 13 elements, focal length 1 to 1.6, f/1.65 to 2.32

- lens: US8072690B2/example-3
- source: US8072690B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.6
- f_number: 1.65 to 2.32
- half_field_deg: 33.1 to 21.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 13 elements and 4 aspheric surfaces. The focal length is 1 to 1.6 at f/1.65 to 2.32, with a
half field of 33.1 degrees at the wide end. The last block of glass stands for the prism and the
cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 33.1 | 1.15 | 1.59 | 0.12 | 0.03 | 0.01422834 |
| 2 | 1.37 | not given | not given | 0.57 | 1.1 | 0.68 | 0.54 | 0.0001561698 |
| 3 | 1.6 | 2.32 | 21.7 | 0.38 | 0.73 | 0.96 | 0.82 | -0.003726531 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.423 | 0.18 | 1.713 / 53.9 | element 1 |
| 2 | 1.463 | 0.4 | air |  |
| 3 | -89.125 | 0.2 | 1.491 / 57.6 | element 2, asphere |
| 4 | 4.626 | 0.74 | air | asphere |
| 5 | -2.054 | 0.09 | 1.4875 / 70.2 | element 3 |
| 6 | 2.583 | d6 | air |  |
| 7 | 30.664 | 0.2 | 1.834 / 37.2 | element 4 |
| 8 | -5.564 | 0.02 | air |  |
| 9 | 3.155 | 0.43 | 1.834 / 37.2 | element 5 |
| 10 | -3.155 | 0.09 | 1.8467 / 23.8 | element 6 |
| 11 | -21.764 | d11 | air |  |
| 12 | 2.446 | 0.19 | 1.5891 / 61.2 | element 7 |
| 13 | -8.882 | d13 | air |  |
| 14 | -11.412 | 0.09 | 1.8035 / 40.4 | element 8, asphere |
| 15 | 2.014 | 0.16 | air | asphere |
| 16 | -4.567 | 0.13 | 1.5891 / 61.2 | element 9 |
| 17 | -1.706 | 0.02 | air |  |
| 18 | -1.405 | 0.07 | 1.7552 / 27.5 | element 10 |
| 19 | 2.036 | 0.38 | 1.497 / 81.6 | element 11 |
| 20 | -2.036 | 0.12 | air |  |
| 21 | 8.731 | 0.36 | 1.7234 / 38 | element 12 |
| 22 | -2.011 | d22 | air |  |
| 23 | 6.632 | 0.25 | 1.618 / 63.4 | element 13 |
| 24 | -5.078 | 0.72 | air |  |
| 25 | infinity | 1.52 | 1.5163 / 64.1 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -101 | 9.534E-03 | 9.374E-02 | 3.745E-01 | -8.921E-01 | 8.26E-01 | -1.436E-01 | -3.621E-01 | 1.423E-01 | 2.088E-01 | -3.918E-02 | -1.69E-01 | 8.178E-02 |
| 4 | -1.004 | 1.181E-03 | 2.265E-01 | -4.117E-01 | 1.024E+00 | -1.238E+00 | 5.493E-02 | 8.004E-01 | 3.007E-02 | -4.563E-01 | -1.564E-01 | 3.03E-01 | -6.233E-02 |
| 14 | 0 | 0 | -2.855E-01 | 0 | 6.33E-01 | -1.355E+00 | 0 | 1.311E+00 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | -2.316E-01 | 0 | 6.133E-01 | -1.303E+00 | 0 | 1.161E+00 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 1.37 | mm | 0.00548 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field of the middle position are not printed.
- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
