# Projection zoom lens, 15 elements, 34 to 57.98 mm, f/1.97 to 2.85

- lens: US8400720B2/example-2
- source: US8400720B2
- example: Example 2, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34 to 57.98
- f_number: 1.97 to 2.85
- half_field_deg: 21.05 to 12.75
- wavelength_um: 0.55
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and image projection apparatus including
the same". It has 15 elements with 2 aspheric surfaces. The focal length is 34 to 57.98 mm at f/1.97
to 2.85, with a half field of 21.05 to 12.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d14 | d17 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 34 | 1.97 | 21.05 | 33.92 | 25.88 | 5.9 | 1.5 | 1.02 | 7.047237 |
| 2 | 46.29 | 2.42 | 15.8 | 13.86 | 18.76 | 9.51 | 6.98 | 19.25 | 6.757644 |
| 3 | 57.98 | 2.85 | 12.75 | 3.62 | 5.6 | 9.85 | 18.49 | 30.59 | 6.380818 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.54 | 6.39 | 1.8118 / 25.42 |  |
| 2 | 22.05 | 9.4 | air |  |
| 3 | 116.41 | 2.5 | 1.5852 / 59.38 | asphere |
| 4 | 37.13 | 8.51 | air | asphere |
| 5 | -38.69 | 1.8 | 1.489 / 70.24 |  |
| 6 | 313.77 | 3.21 | 1.8118 / 25.42 |  |
| 7 | -117.02 | 2.85 | air |  |
| 8 | -177.81 | 2.95 | 1.732 / 54.68 |  |
| 9 | -69.71 | d9 | air |  |
| 10 | 57.53 | 4.29 | 1.732 / 54.68 |  |
| 11 | 463.14 | d11 | air |  |
| 12 | 57.09 | 2.96 | 1.8118 / 25.42 |  |
| 13 | 204.17 | 5 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -256.48 | 1.5 | 1.7038 / 30.13 |  |
| 16 | 28.62 | 5.44 | 1.5181 / 64.14 |  |
| 17 | -101.39 | d17 | air |  |
| 18 | 36.89 | 4.21 | 1.5181 / 64.14 |  |
| 19 | -62.85 | 2.3 | 1.6771 / 32.10 |  |
| 20 | 30.19 | 6.54 | air |  |
| 21 | -20.77 | 1.35 | 1.7249 / 34.71 |  |
| 22 | 90.07 | 8.56 | 1.489 / 70.24 |  |
| 23 | -27.08 | 1 | air |  |
| 24 | 144.18 | 7.99 | 1.4983 / 81.54 |  |
| 25 | -38.45 | d25 | air |  |
| 26 | 82.04 | 4.55 | 1.8155 / 22.76 |  |
| 27 | -306.37 | 1.51 | air |  |
| 28 | infinity | 31.74 | 1.5181 / 64.14 | plane plate |
| 29 | infinity | 7.5 | 1.5181 / 64.14 | plane plate |
| 30 | infinity | 19.5 | 1.8119 / 25.43 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.535E-06 | 4.84E-09 | -4.557E-13 | -4.466E-14 | 1.632E-17 |
| 4 | 0 | -1.084E-05 | -1.282E-09 | 1.422E-12 | -8.458E-14 | 5.324E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.136 | printed | Table 2 |
| f_2 | focal length | position 2 | 46.29 | mm | 0.185 | printed | Table 2 |
| f_3 | focal length | position 3 | 57.98 | mm | 0.232 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image distance is used behind the last prism; the patent prints only the back focus
  in air.
- Misprint corrected: d5 stands behind surface 23 and 1.00 behind surface 25. They are exchanged, as
  in examples 1, 3 and 4: only then do the printed focal lengths of all positions come out and the
  picture is sharp.
- The table prints the indices for about 550 nm, the green reference wavelength of the patent,
  although the heading says nd: S-FSL5 1.4890, S-BSL7 1.5181. The Abbe numbers are those of the d
  line.
- The table was read by an AI from the text of the patent and traced before it was taken.
