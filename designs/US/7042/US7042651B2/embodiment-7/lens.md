# Zoom lens, 8 elements, 3.33 to 9.37 mm, f/2.8 to 4.95

- lens: US7042651B2/embodiment-7
- source: US7042651B2
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 9.37
- f_number: 2.8 to 4.95
- half_field_deg: 34.545 to 11.515
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 8 elements
and 6 aspheric surfaces. The focal length is 3.33 to 9.37 mm at f/2.8 to 4.95, with a half field of
34.545 to 11.515 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.33 | 2.8 | 34.545 | 5.32 | 0.5 | 1.62 | 0.5110107 |
| 2 | 5.59 | 3.73 | 19.615 | 2.64 | 1.35 | 3.44 | 0.5371748 |
| 3 | 9.37 | 4.95 | 11.515 | 0.5 | 3.53 | 3.42 | 0.5207498 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.93 | 0.5 | 1.6385 / 55.4 | element 1, asphere |
| 2 | 3.18 | 0.85 | air |  |
| 3 | 10.06 | 0.98 | 1.7552 / 27.5 | element 2 |
| 4 | -10.51 | 0.5 | 1.6584 / 50.9 | element 3 |
| 5 | 14.65 | d5 | air | asphere |
| 6 | infinity | 0 | air | stop |
| 7 | 3.22 | 0.99 | 1.6204 / 60.3 | element 4, asphere |
| 8 | -10.04 | 0.1 | air |  |
| 9 | 4.3 | 0.89 | 1.6204 / 60.3 | element 5 |
| 10 | -7.65 | 0.5 | 1.7552 / 27.5 | element 6 |
| 11 | 3.58 | d11 | air | asphere |
| 12 | -7.53 | 0.5 | 1.4875 / 70.2 | element 7 |
| 13 | 4.52 | d13 | air | asphere |
| 14 | 6.54 | 1.5 | 1.6204 / 60.3 | element 8 |
| 15 | -6.01 | 0.1 | air | asphere |
| 16 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.115E-03 | 4.9798E-05 | -2.0056E-07 |
| 5 | 0 | -3.3552E-03 | -1.9526E-05 | -1.5257E-06 |
| 7 | 0 | -1.0088E-03 | -2.3761E-04 | -2.5064E-06 |
| 11 | 0 | 1.3851E-02 | 1.8117E-03 | 7.506E-04 |
| 13 | 0 | 1.2216E-03 | -1.3739E-03 | 1.6669E-04 |
| 15 | 0 | 2.8889E-03 | -2.8165E-05 | 5.2766E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 5.59 | mm | 0.006 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 9.37 | mm | 0.006 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 (c) of surface 15 is printed as 5.2766 x 10^-3, which destroys the picture away from the axis
  (light spot 0.2 to 1.5 mm). 10^-6 is used; 10^-7 fits as well (the other embodiments have 10^-7 to
  8 x 10^-6).
- The table was read by an AI from the text of the patent and traced before it was taken.
