# Zoom lens, 8 elements, 5.78 to 22.5 mm, f/2.85 to 4.86

- lens: US7075732B2/example-1
- source: US7075732B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.78 to 22.5
- f_number: 2.85 to 4.86
- half_field_deg: 39.25 to 11.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and imaging system
incorporating the same". It has 8 elements and 3 aspheric surfaces. The focal length is 5.78 to 22.5
mm at f/2.85 to 4.86, with a half field of 39.25 to 11.3 degrees. The table gives 3 positions.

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
| 1 | 5.78 | 2.85 | 39.25 | 31.27 | 5.77 | 5.27 | 1.077809 |
| 2 | 11.4 | 3.41 | 21.9 | 11.71 | 13.82 | 6.22 | 1.076633 |
| 3 | 22.5 | 4.86 | 11.3 | 3.43 | 33.94 | 3.79 | 1.039496 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.86 | 1.2 | 1.741 / 52.64 | element 1 |
| 2 | 11.241 | 3.12 | air |  |
| 3 | 20.005 | 1.3 | 1.7433 / 49.33 | element 2 |
| 4 | 8.091 | 3.98 | air | asphere |
| 5 | 15.491 | 3.01 | 1.84666 / 23.78 | element 3 |
| 6 | 33.328 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 16.975 | 1.58 | 1.6935 / 53.21 | element 4, asphere |
| 9 | 38.888 | 0.28 | air |  |
| 10 | 9.759 | 4.61 | 1.72 / 43.69 | element 5 |
| 11 | 47.955 | 0.89 | 1.84666 / 23.78 | element 6 |
| 12 | 7.899 | 1.51 | air |  |
| 13 | 22.43 | 2.8 | 1.48749 / 70.23 | element 7 |
| 14 | -19.802 | d14 | air | asphere |
| 15 | 20.122 | 2.85 | 1.497 / 81.54 | element 8 |
| 16 | -152.133 | d16 | air |  |
| 17 | infinity | 1.3 | 1.54771 / 62.84 | plate |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.842 | -6.74445E-07 | -2.55662E-07 | -4.63462E-10 | -3.76434E-11 |
| 8 | -0.85 | -1.89434E-05 | -7.45889E-08 | 0 | 0 |
| 14 | -0.429 | 6.19289E-05 | 6.31162E-08 | 4.88137E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.78 | mm | 0.0231 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 11.4 | mm | 0.0456 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 22.5 | mm | 0.09 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
