# Zoom projection lens, 14 elements, focal length 1 to 1.59, f/1.62 to 2.32

- lens: US8072690B2/example-2
- source: US8072690B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.59
- f_number: 1.62 to 2.32
- half_field_deg: 35.3 to 23.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 14 elements and 4 aspheric surfaces. The focal length is 1 to 1.59 at f/1.62 to 2.32, with a
half field of 35.3 degrees at the wide end. The last block of glass stands for the prism and the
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
| 1 | 1 | 1.62 | 35.3 | 1.25 | 1.82 | 0.13 | 0.03 | -0.006299994 |
| 2 | 1.37 | not given | not given | 0.59 | 1.28 | 0.78 | 0.58 | -0.01259176 |
| 3 | 1.59 | 2.32 | 23.6 | 0.38 | 0.88 | 1.08 | 0.88 | -0.002227772 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.359 | 0.13 | 1.5891 / 61.2 | element 1 |
| 2 | 1.575 | 0.4 | air |  |
| 3 | -70.26 | 0.21 | 1.491 / 57.6 | element 2, asphere |
| 4 | 6.821 | 0.31 | air | asphere |
| 5 | 4.788 | 0.1 | 1.4875 / 70.2 | element 3 |
| 6 | 1.894 | 0.47 | air |  |
| 7 | -2.757 | 0.09 | 1.4875 / 70.2 | element 4 |
| 8 | 6.739 | d8 | air |  |
| 9 | 29.228 | 0.21 | 1.834 / 37.2 | element 5 |
| 10 | -6.387 | 0.02 | air |  |
| 11 | 3.53 | 0.47 | 1.834 / 37.2 | element 6 |
| 12 | -3.381 | 0.1 | 1.8467 / 23.8 | element 7 |
| 13 | -23.25 | d13 | air |  |
| 14 | 2.719 | 0.2 | 1.5891 / 61.2 | element 8 |
| 15 | -9.973 | d15 | air |  |
| 16 | -15.502 | 0.1 | 1.8035 / 40.4 | element 9, asphere |
| 17 | 2.113 | 0.16 | air | asphere |
| 18 | -9.189 | 0.17 | 1.4875 / 70.2 | element 10 |
| 19 | -1.913 | 0.03 | air |  |
| 20 | -1.516 | 0.07 | 1.7552 / 27.5 | element 11 |
| 21 | 2.213 | 0.4 | 1.497 / 81.6 | element 12 |
| 22 | -2.146 | 0.16 | air |  |
| 23 | 11.554 | 0.39 | 1.7234 / 38 | element 13 |
| 24 | -2.134 | d24 | air |  |
| 25 | 6.484 | 0.28 | 1.5891 / 61.2 | element 14 |
| 26 | -4.808 | 0.78 | air |  |
| 27 | infinity | 1.65 | 1.5163 / 64.1 | glass block or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 30.925 | 3.795E-03 | 1.759E-01 | 1.129E-01 | -5.025E-01 | 5.367E-01 | -1.137E-01 | -2.017E-01 | 6.875E-02 | 9.897E-02 | -1.222E-02 | -6.378E-02 | 2.627E-02 |
| 4 | -63.916 | -1.521E-03 | 3.194E-01 | -4.88E-01 | 8.029E-01 | -7.294E-01 | -1.474E-03 | 3.815E-01 | 1.427E-02 | -1.828E-01 | -3.439E-02 | 8.12E-02 | -1.523E-02 |
| 16 | 0 | 0 | -1.917E-01 | 0 | 2.644E-01 | -4.352E-01 | 0 | 3.352E-01 | 0 | 0 | 0 | 0 | 0 |
| 17 | 0 | 0 | -1.464E-01 | 0 | 2.439E-01 | -3.889E-01 | 0 | 2.433E-01 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1.37 | mm | 0.00548 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 1.59 | mm | 0.00636 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field of the middle position are not printed.
- Surface 14 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
