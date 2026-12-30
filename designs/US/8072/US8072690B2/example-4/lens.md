# Zoom projection lens, 14 elements, focal length 1 to 1.5, f/1.62 to 2.32

- lens: US8072690B2/example-4
- source: US8072690B2
- example: Table 7 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.5
- f_number: 1.62 to 2.32
- half_field_deg: 37.7 to 26.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 14 elements and 4 aspheric surfaces. The focal length is 1 to 1.5 at f/1.62 to 2.32, with a
half field of 37.7 degrees at the wide end. The last block of glass stands for the prism and the
cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.62 | 37.7 | 1.36 | 2.24 | 0.14 | 0.03 | -0.006111465 |
| 2 | 1.37 | not given | not given | 0.62 | 1.49 | 1.06 | 0.6 | -0.01002615 |
| 3 | 1.5 | 2.32 | 26.8 | 0.47 | 1.18 | 1.32 | 0.8 | -0.008401111 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.899 | 0.14 | 1.5891 / 61.2 | element 1 |
| 2 | 1.711 | 0.47 | air |  |
| 3 | -4.25 | 0.23 | 1.491 / 57.6 | element 2, asphere |
| 4 | -26.582 | 0.32 | air | asphere |
| 5 | 5.755 | 0.11 | 1.4875 / 70.2 | element 3 |
| 6 | 1.89 | 0.59 | air |  |
| 7 | -2.444 | 0.1 | 1.4875 / 70.2 | element 4 |
| 8 | -11.988 | d8 | air |  |
| 9 | -124.819 | 0.22 | 1.834 / 37.2 | element 5 |
| 10 | -6.283 | 0.02 | air |  |
| 11 | 3.845 | 0.54 | 1.834 / 37.2 | element 6 |
| 12 | -3.522 | 0.11 | 1.8467 / 23.8 | element 7 |
| 13 | -20.721 | d13 | air |  |
| 14 | 3.675 | 0.2 | 1.5891 / 61.2 | element 8 |
| 15 | -12.348 | d15 | air |  |
| 16 | -2.843 | 0.11 | 1.8035 / 40.4 | element 9, asphere |
| 17 | 4.931 | 0.12 | air | asphere |
| 18 | 23.866 | 0.24 | 1.4875 / 70.2 | element 10 |
| 19 | -1.805 | 0.02 | air |  |
| 20 | -2.093 | 0.08 | 1.7552 / 27.5 | element 11 |
| 21 | 2.343 | 0.4 | 1.497 / 81.6 | element 12 |
| 22 | -3.407 | 0.23 | air |  |
| 23 | 13.27 | 0.42 | 1.7234 / 38 | element 13 |
| 24 | -2.364 | d24 | air |  |
| 25 | 8.589 | 0.31 | 1.5891 / 61.2 | element 14 |
| 26 | -4.664 | 0.85 | air |  |
| 27 | infinity | 1.81 | 1.5163 / 64.1 | glass block or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -38.462 | -1.433E-03 | 2.435E-01 | 1.428E-02 | -3.598E-01 | 3.512E-01 | -4.363E-02 | -1.099E-01 | 1.719E-02 | 3.983E-02 | 1.729E-03 | -1.718E-02 | 4.626E-03 |
| 4 | 0.006 | -1.894E-02 | 4.33E-01 | -5.14E-01 | 5.48E-01 | -3.781E-01 | -1.567E-02 | 1.618E-01 | -1.298E-03 | -6.649E-02 | -2.919E-03 | 3.43E-02 | -1.302E-02 |
| 16 | 0 | 0 | 7.442E-02 | 0 | -3.366E-01 | 0 | 4.746E-01 | 0 | -2.832E-01 | 0 | 0 | 0 | 0 |
| 17 | 0 | 0 | 1.194E-01 | 0 | -3.285E-01 | 0 | 4.45E-01 | 0 | -2.642E-01 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 1.37 | mm | 0.00548 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 1.5 | mm | 0.006 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field of the middle position are not printed.
- Surface 14 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
