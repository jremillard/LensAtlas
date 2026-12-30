# Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/2.01 to 2.61

- lens: US12656588B2/example-1
- source: US12656588B2
- example: Example 1, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 46.74
- f_number: 2.01 to 2.61
- half_field_deg: 37.24 to 19.81
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 15
elements with 3 aspheric surfaces. The focal length is 22.48 to 46.74 mm at f/2.01 to 2.61, with a
half field of 37.24 to 19.81 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2390 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d20 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.48 | 2.01 | 37.24 | 30.599 | 25.09 | 2.302 | 15.568 | 1 | 0.8 | 11.91431 |
| 2 | 46.74 | 2.61 | 19.81 | 4.923 | 1 | 27.076 | 3.854 | 15 | 23.309 | 12.29295 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.596 | 3.133 | 1.623 / 58.17 |  |
| 2 | 32.13 | 1.563 | air |  |
| 3 | 17.271 | 2.56 | 1.535 / 55.71 | asphere |
| 4 | 13.823 | 16.494 | air | asphere |
| 5 | -102.402 | 2 | 1.497 / 81.55 |  |
| 6 | 94.068 | d6 | air |  |
| 7 | 259.777 | 3.649 | 1.7205 / 34.71 |  |
| 8 | -267.783 | 0.8 | air |  |
| 9 | 78.29 | 10.254 | 1.762 / 40.10 |  |
| 10 | -53.252 | 1.2 | 1.7552 / 27.51 |  |
| 11 | -231.426 | d11 | air |  |
| 12 | 44.452 | 6.848 | 1.497 / 81.55 |  |
| 13 | -298.356 | d13 | air |  |
| 14 | -102.274 | 1.2 | 1.5163 / 64.14 |  |
| 15 | 41.048 | d15 | air |  |
| 16 | -27.492 | 1.4 | 1.5831 / 59.39 | asphere |
| 17 | -80 | 1.112 | air |  |
| 18 | 942.643 | 1.2 | 1.7552 / 27.51 |  |
| 19 | 69.537 | 6.334 | 1.497 / 81.55 |  |
| 20 | -22.683 | d20 | air |  |
| 21 | -34.35 | 1.2 | 1.7552 / 27.51 |  |
| 22 | 54.017 | 6.11 | 1.497 / 81.55 |  |
| 23 | -70.335 | 0.5 | air |  |
| 24 | 174.757 | 7.022 | 1.7552 / 27.51 |  |
| 25 | -44.562 | d25 | air |  |
| 26 | 71.554 | 6.062 | 1.497 / 81.55 |  |
| 27 | -157.933 | 5.1 | air |  |
| 28 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 29 | infinity | d29 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.878 | -3.545002E-05 | 3.940472E-08 | -2.718503E-11 | 7.571079E-15 | -2.379045E-18 | -2.668105E-21 | 2.455242E-24 | 1.270225E-26 | -1.847579E-29 |
| 4 | -0.939 | -4.219137E-05 | 4.95173E-08 | -3.833998E-11 | 6.852409E-15 | 1.238344E-18 | 8.143484E-21 | 9.57253E-25 | -5.566497E-26 | 4.280899E-29 |
| 16 | 2.387 | 2.546338E-06 | 4.995544E-09 | 4.707074E-10 | -5.274175E-12 | 4.665867E-14 | -1.367595E-16 | 9.456857E-29 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 2 |
| f_2 | focal length | position 2 | 46.74 | mm | 0.187 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light does not focus at the printed last distance of 10.36 mm: at the wide end it focuses 1.5
  mm further back. Focal lengths and total length agree with the printed values and no single
  misprint could be proven, so one of the spaces behind the last lens is probably wrong. The last
  distance used here is calculated.
- The Abbe number of surface 11 is not printed. 27.51 is taken, as for the same index at surfaces
  19, 22 and 25.
- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
