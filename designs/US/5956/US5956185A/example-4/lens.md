# Zoom lens, 11 elements, 39.127 to 87.01 mm, f/2.9 to 5.79

- lens: US5956185A/example-4
- source: US5956185A
- example: Fourth example, TABLE 7 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.127 to 87.01
- f_number: 2.9 to 5.79
- half_field_deg: 29.19 to 13.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact camera zoom lens system".
It has 11 elements and 1 aspheric surface. The focal length is 39.127 to 87.01 mm at f/2.9 to 5.79,
with a half field of 29.19 to 13.81 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.127 | 2.9 | 29.19 | 4.5881 | 15.2116 | 7.828 |
| 2 | 87.01 | 5.79 | 13.81 | 18.2995 | 1.0059 | 52.292 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.4 | 1.81 | 1.84666 / 23.78 | element 1 |
| 2 | -41.385 | 0.1 | air |  |
| 3 | -721.8 | 2.09 | 1.56907 / 71.3 | element 2 |
| 4 | -32.703 | d4 | air |  |
| 5 | -34.608 | 0.8 | 1.62299 / 58.12 | element 3 |
| 6 | 10.157 | 4.8 | 1.81474 / 37.03 | element 4 |
| 7 | 100 | 1.81 | air | asphere |
| 8 | -32.74 | 4 | 1.6727 / 33.17 | element 5 |
| 9 | -82.622 | 0.15 | air |  |
| 10 | 275.667 | 3.11 | 1.583313 / 59.46 | element 6 |
| 11 | -27.255 | 0.12 | air |  |
| 12 | -519.1 | 4.71 | 1.56907 / 71.3 | element 7 |
| 13 | -12.466 | 1.08 | 1.84666 / 23.78 | element 8 |
| 14 | -20.142 | d14 | air |  |
| 15 | -1850 | 2.64 | 1.84666 / 23.78 | element 9 |
| 16 | -45.11 | 0.25 | air |  |
| 17 | -180.784 | 1.2 | 1.8042 / 46.5 | element 10 |
| 18 | 43.88 | 7.44 | air |  |
| 19 | -19.567 | 1.2 | 1.8042 / 46.5 | element 11 |
| 20 | -51.071 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.18102275 | 5.124086557E-05 | 7.66142725E-08 | 1.933346358E-09 | -6.058939912E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.127 | mm | 0.157 | printed | Fourth example, TABLE 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.828 | mm | 0.234762 | printed | Fourth example, TABLE 7 in text.md |
| f_2 | focal length | position 2 | 87.01 | mm | 0.348 | printed | Fourth example, TABLE 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.292 | mm | 0.52206 | printed | Fourth example, TABLE 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the first and the second lens group and lets it move with the
  second one, but the table does not have it. The first surface of the second group is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
