# Zoom lens, embodiment 4

- lens: US5793534A/embodiment-4
- source: US5793534A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.719 to 48.069
- f_number: 2.9 to 5.45
- half_field_deg: 41.76 to 24.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Fast wide angle zoom lens". It
has 11 elements and 3 aspheric surfaces. The focal length is 24.719 to 48.069 mm at f/2.9 to 5.45,
with a half field of 41.76 to 24.42 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 24.719 | 2.9 | 41.76 | 5.7535 | 6.8599 | 6.609 |
| 2 | 48.069 | 5.45 | 24.42 | 1 | 1.3037 | 30.366 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.734 | 1.5 | 1.66892 / 44.91 | element 1, asphere |
| 2 | 16.052 | 2.43 | air |  |
| 3 | 32.416 | 2.85 | 1.84666 / 23.78 | element 2 |
| 4 | -530.419 | d4 | air |  |
| 5 | 22.305 | 3.49 | 1.5924 / 66.67 | element 3 |
| 6 | -11.099 | 1.5 | 1.7995 / 42.34 | element 4 |
| 7 | 28.922 | 1.53 | air | asphere |
| 8 | infinity | 1.3 | air | stop |
| 9 | -48.839 | 1.23 | 1.80518 / 25.46 | element 5 |
| 10 | -71.071 | 0.15 | air |  |
| 11 | -58.244 | 1.49 | 1.72 / 50.34 | element 6 |
| 12 | -17.96 | 0.74 | air |  |
| 13 | 59.422 | 2.67 | 1.84666 / 23.78 | element 7 |
| 14 | 23.482 | 5 | 1.6935 / 53.54 | element 8 |
| 15 | -16.732 | d15 | air | asphere |
| 16 | -48.609 | 2.5 | 1.84666 / 23.78 | element 9 |
| 17 | -21.333 | 0.12 | air |  |
| 18 | -61.962 | 1.51 | 1.8045 / 39.64 | element 10 |
| 19 | 45.574 | 5.93 | air |  |
| 20 | -11.72 | 1.5 | 1.8042 / 46.5 | element 11 |
| 21 | -36.823 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 54.3832934474 | -6.562234374127E-06 | 7.219504244675E-08 | -4.088911196167E-10 | 7.407278977319E-13 |
| 7 | -29.1298141709 | 1.928969611912E-04 | -1.724756285323E-06 | 1.133262480951E-08 | 1.048614616561E-10 |
| 15 | -6.170735906 | -1.468424522712E-04 | 1.126824384675E-06 | -9.569454336483E-09 | 4.169232591678E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.719 | mm | 0.0989 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.609 | mm | 0.148314 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 48.069 | mm | 0.192 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.366 | mm | 0.288414 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the spaces the other way round: z1 from 5.7535 to 6.8599 and z2 from 1.0000 to
  1.3037. Read as z1 from 5.7535 to 1.0000 and z2 from 6.8599 to 1.3037, as in the other
  embodiments.
- The table prints the index 1.68892 of the first lens. With 1.66892 the focal lengths and image
  distances of both positions come out as printed, so 1.66892 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
