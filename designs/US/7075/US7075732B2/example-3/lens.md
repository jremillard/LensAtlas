# Zoom lens, 8 elements, 5.84 to 22.504 mm, f/2.84 to 4.82

- lens: US7075732B2/example-3
- source: US7075732B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.84 to 22.504
- f_number: 2.84 to 4.82
- half_field_deg: 38.9 to 11.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and imaging system
incorporating the same". It has 8 elements and 2 aspheric surfaces. The focal length is 5.84 to
22.504 mm at f/2.84 to 4.82, with a half field of 38.9 to 11.35 degrees. The table gives 3
positions.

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
| 1 | 5.84 | 2.84 | 38.9 | 31.46 | 3.53 | 6.99 | 0.9691857 |
| 2 | 11.501 | 3.37 | 21.8 | 11.93 | 12.82 | 7.12 | 0.9771895 |
| 3 | 22.504 | 4.82 | 11.35 | 3.64 | 33.1 | 3.66 | 1.228907 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.881 | 1.21 | 1.72916 / 54.68 | element 1 |
| 2 | 12.531 | 3.5 | air |  |
| 3 | 21.795 | 1.3 | 1.7433 / 49.33 | element 2 |
| 4 | 8.298 | 4.02 | air | asphere |
| 5 | 16.122 | 3.39 | 1.84666 / 23.78 | element 3 |
| 6 | 36.855 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 15.694 | 2.25 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 34.961 | 0.24 | air |  |
| 10 | 9.281 | 2.99 | 1.757 / 47.82 | element 5 |
| 11 | 28.352 | 1.46 | 1.84666 / 23.78 | element 6 |
| 12 | 7.211 | 1.27 | air |  |
| 13 | 45.498 | 2.83 | 1.48749 / 70.23 | element 7 |
| 14 | -16.301 | d14 | air |  |
| 15 | 19.658 | 2.7 | 1.497 / 81.54 | element 8 |
| 16 | -120.48 | d16 | air |  |
| 17 | infinity | 1.3 | 1.54771 / 62.84 | plate |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.869 | 7.72245E-06 | 2.93661E-08 | -1.6281E-09 | -1.46177E-11 |
| 8 | -2.394 | 2.73461E-05 | -1.1135E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.84 | mm | 0.0234 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 11.501 | mm | 0.046 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 22.504 | mm | 0.09 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
