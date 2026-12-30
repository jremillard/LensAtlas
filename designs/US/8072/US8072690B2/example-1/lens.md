# Zoom projection lens, 13 elements, focal length 1 to 1.59, f/1.65 to 2.32

- lens: US8072690B2/example-1
- source: US8072690B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.59
- f_number: 1.65 to 2.32
- half_field_deg: 35.3 to 23.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 13 elements and 4 aspheric surfaces. The focal length is 1 to 1.59 at f/1.65 to 2.32, with a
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
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 35.3 | 1.25 | 1.83 | 0.13 | 0.03 | 0.0005036637 |
| 2 | 1.37 | not given | not given | 0.61 | 1.29 | 0.78 | 0.57 | -0.01473848 |
| 3 | 1.59 | 2.32 | 23.6 | 0.41 | 0.9 | 1.08 | 0.85 | -0.01044368 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.187 | 0.19 | 1.713 / 53.9 | element 1 |
| 2 | 1.568 | 0.41 | air |  |
| 3 | -178.759 | 0.21 | 1.491 / 57.6 | element 2, asphere |
| 4 | 4.745 | 0.84 | air | asphere |
| 5 | -2.447 | 0.09 | 1.4875 / 70.2 | element 3 |
| 6 | 3.078 | d6 | air |  |
| 7 | 23.533 | 0.21 | 1.834 / 37.2 | element 4 |
| 8 | -6.517 | 0.02 | air |  |
| 9 | 3.565 | 0.45 | 1.834 / 37.2 | element 5 |
| 10 | -3.565 | 0.1 | 1.8467 / 23.8 | element 6 |
| 11 | -20.597 | d11 | air |  |
| 12 | 2.669 | 0.2 | 1.5891 / 61.2 | element 7 |
| 13 | -9.551 | d13 | air |  |
| 14 | -9.361 | 0.09 | 1.8035 / 40.4 | element 8, asphere |
| 15 | 2.218 | 0.16 | air | asphere |
| 16 | -6.348 | 0.16 | 1.5891 / 61.2 | element 9 |
| 17 | -1.726 | 0.02 | air |  |
| 18 | -1.468 | 0.08 | 1.7552 / 27.5 | element 10 |
| 19 | 2.214 | 0.39 | 1.497 / 81.6 | element 11 |
| 20 | -2.214 | 0.17 | air |  |
| 21 | 11.482 | 0.38 | 1.7234 / 38 | element 12 |
| 22 | -2.158 | d22 | air |  |
| 23 | 7.659 | 0.28 | 1.618 / 63.4 | element 13 |
| 24 | -4.773 | 0.78 | air |  |
| 25 | infinity | 1.65 | 1.5163 / 64.1 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -101 | 1.765E-02 | 8.028E-02 | 2.682E-01 | -5.926E-01 | 5.053E-01 | -8.093E-02 | -1.88E-01 | 6.811E-02 | 9.208E-02 | -1.592E-02 | -6.327E-02 | 2.82E-02 |
| 4 | -1.003 | 9.539E-03 | 1.858E-01 | -2.966E-01 | 6.786E-01 | -7.577E-01 | 3.087E-02 | 4.157E-01 | 1.438E-02 | -2.012E-01 | -6.352E-02 | 1.134E-01 | -2.15E-02 |
| 14 | 0 | 0 | -2.257E-01 | 0 | 4.21E-01 | 0 | -7.636E-01 | 0 | 6.273E-01 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | -1.803E-01 | 0 | 4.055E-01 | 0 | -7.346E-01 | 0 | 5.555E-01 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 1.37 | mm | 0.00548 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 1.59 | mm | 0.00636 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field of the middle position are not printed.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
