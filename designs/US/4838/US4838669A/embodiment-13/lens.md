# Zoom lens, 7 elements, 36 to 67.9 mm, f/4.5 to 5.6

- lens: US4838669A/embodiment-13
- source: US4838669A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 4.5 to 5.6
- half_field_deg: 30.95 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 36 to 67.9 mm at f/4.5 to 5.6, with a half
field of 30.95 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 4.5 | 30.95 | 11.641 | 7.009868 |
| 2 | 50 | not given | not given | 6.066 | 20.98209 |
| 3 | 67.9 | 5.6 | 17.65 | 2.288 | 38.84052 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.913 | 2.42 | 1.6727 / 32.1 | element 1 |
| 2 | 33.304 | 2.2 | air |  |
| 3 | -17.608 | 1.2 | 1.80518 / 25.43 | element 2 |
| 4 | -1401.806 | 1.55 | air |  |
| 5 | 86.311 | 3.27 | 1.57309 / 42.57 | element 3 |
| 6 | -45.328 | 0.15 | air |  |
| 7 | 41.068 | 3.29 | 1.57135 / 52.92 | element 4 |
| 8 | -18.837 | 0.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | infinity | 3.86 | 1.57135 / 52.92 | element 5 |
| 11 | -27.788 | 0.15 | air | asphere |
| 12 | -71.058 | 1.2 | 1.741 / 52.68 | element 6 |
| 13 | 57.039 | 5.8 | air |  |
| 14 | -10.218 | 1.75 | 1.734 / 51.49 | element 7 |
| 15 | -21.143 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 4.9318E-05 | -3.2483E-09 | 6.5242E-10 |
| 11 | 0 | -3.867E-05 | 1.3024E-08 | -2.2976E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
