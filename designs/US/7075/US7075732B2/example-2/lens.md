# Zoom lens, 8 elements, 5.8 to 22.5 mm, f/2.84 to 4.8

- lens: US7075732B2/example-2
- source: US7075732B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 22.5
- f_number: 2.84 to 4.8
- half_field_deg: 38.95 to 11.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and imaging system
incorporating the same". It has 8 elements and 3 aspheric surfaces. The focal length is 5.8 to 22.5
mm at f/2.84 to 4.8, with a half field of 38.95 to 11.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.84 | 38.95 | 30.62 | 4.56 | 5.79 | 1.037871 |
| 2 | 11.514 | 3.42 | 21.6 | 11.65 | 13.89 | 5.36 | 1.327047 |
| 3 | 22.5 | 4.8 | 11.25 | 3.2 | 32.82 | 2.99 | 1.026307 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.867 | 1.24 | 1.7859 / 44.2 | element 1 |
| 2 | 11.136 | 3.38 | air |  |
| 3 | 23.278 | 1.3 | 1.7433 / 49.33 | element 2 |
| 4 | 8.404 | 3.03 | air | asphere |
| 5 | 15.998 | 3.11 | 1.84666 / 23.78 | element 3 |
| 6 | 51.708 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 18.343 | 2.11 | 1.6935 / 53.21 | element 4, asphere |
| 9 | 39.619 | 0.05 | air |  |
| 10 | 9.929 | 4.62 | 1.72 / 43.69 | element 5 |
| 11 | 41.025 | 1.04 | 1.84666 / 23.78 | element 6 |
| 12 | 8.029 | 1.18 | air |  |
| 13 | 26.936 | 2.19 | 1.497 / 81.54 | element 7 |
| 14 | -15.731 | d14 | air |  |
| 15 | 19.932 | 3.34 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -135.37 | d16 | air |  |
| 17 | infinity | 1.3 | 1.54771 / 62.84 | plate |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.841 | -3.18836E-05 | -2.83895E-07 | 3.4226E-11 | -3.52479E-11 |
| 8 | -6.573 | 7.72043E-05 | -8.85647E-07 | 0 | 0 |
| 15 | -17.194 | 2.23176E-04 | -2.70882E-06 | 1.96635E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 11.514 | mm | 0.0461 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 22.5 | mm | 0.09 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
