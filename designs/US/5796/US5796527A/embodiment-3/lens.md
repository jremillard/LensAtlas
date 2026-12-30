# Zoom lens, 5 elements, 38.8186 to 97.9851 mm, f/4 to 10

- lens: US5796527A/embodiment-3
- source: US5796527A
- example: Embodiment 3, table 3 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8186 to 97.9851
- f_number: 4 to 10
- half_field_deg: 29.45 to 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Small zoom optical system". It has 5 elements and
2 aspheric surfaces. The focal length is 38.8186 to 97.9851 mm at f/4 to 10, with a half field of
29.45 to 12.5 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 38.8186 | 4 | 29.45 | 14.6093 | 9.5284 |
| 2 | 62.8123 | 6.4 | 19.1 | 7.2634 | 33.4025 |
| 3 | 97.9851 | 10 | 12.5 | 2.9973 | 68.3999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.1829 | 1.88 | 1.86074 / 23 | element 1 |
| 2 | -22.4096 | 0.13 | air |  |
| 3 | 29.9601 | 2.26 | 1.58518 / 30.2 | element 2, asphere |
| 4 | 20.3638 | 4.4 | air |  |
| 5 | 90.0185 | 5.03 | 1.48749 / 70.4 | element 3 |
| 6 | -12.5711 | 0.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -36.6064 | 3.02 | 1.58518 / 30.2 | element 4, asphere |
| 9 | -29.0312 | 5.78 | air |  |
| 10 | -11.4707 | 1.81 | 1.78797 / 47.5 | element 5 |
| 11 | -30.6941 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.79345E-05 | -4.46452E-07 | -1.0552E-08 | 4.99894E-11 |
| 8 | 0 | 4.80795E-05 | 2.12523E-07 | 1.62692E-09 | -1.53185E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8186 | mm | 0.155 | printed | Embodiment 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.5284 | mm | 0.2329116 | printed | Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 62.8123 | mm | 0.251 | printed | Embodiment 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 33.4025 | mm | 0.3768738 | printed | Embodiment 3, table 3 in text.md |
| f_3 | focal length | position 3 | 97.9851 | mm | 0.392 | printed | Embodiment 3, table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.3999 | mm | 0.5879106 | printed | Embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 8: the patent prints A6 = -2.12523 x 10^-7. The minus sign is taken as a misprint: with
  plus the blur on the axis at the long end falls from 0.32 to 0.006 mm, and the picture is sharper
  at all three positions. The focal lengths do not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
