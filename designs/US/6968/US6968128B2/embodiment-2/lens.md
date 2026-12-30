# Zoom lens, 7 elements, 4.65 to 8.86 mm, f/2.88 to 4.13

- lens: US6968128B2/embodiment-2
- source: US6968128B2
- example: Numerical Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 8.86
- f_number: 2.88 to 4.13
- half_field_deg: 35.8 to 20.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the same". It has
7 elements and 3 aspheric surfaces. The focal length is 4.65 to 8.86 mm at f/2.88 to 4.13, with a
half field of 35.8 to 20.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 2.88 | 35.8 | 7.4 | 1.89 | 2.76 | 1.307567 |
| 2 | 6.84 | not given | not given | 3.81 | 1.78 | 5.74 | 1.31504 |
| 3 | 8.86 | 4.13 | 20.7 | 2.11 | 1.98 | 8.41 | 1.315488 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.41 | 1.2 | 1.74013 / 49.2 | element 1 |
| 2 | 2.907 | 1.81 | air | asphere |
| 3 | 5.519 | 1.6 | 1.84666 / 23.9 | element 2 |
| 4 | 9.477 | d4 | air |  |
| 5 | infinity | 0.59 | air | stop |
| 6 | 4.065 | 2 | 1.68707 / 52.6 | element 3, asphere |
| 7 | -13.092 | 0.2 | air |  |
| 8 | 48.205 | 0.7 | 1.83243 / 23.9 | element 4 |
| 9 | 4.471 | d9 | air | asphere |
| 10 | 43.811 | 1.5 | 1.48749 / 70.2 | element 5 |
| 11 | -12.023 | d11 | air |  |
| 12 | 13.248 | 1.5 | 1.696797 / 55.5 | element 6 |
| 13 | -446.589 | 1 | air |  |
| 14 | infinity | 2.61 | 1.51633 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.62957 | 5.23543E-03 | -4.56125E-05 | 8.70345E-07 | 1.10972E-07 |
| 6 | 0.426982 | -1.65814E-03 | -1.3017E-04 | -1.60072E-05 | 5.41461E-07 |
| 9 | 0 | 3.12173E-03 | 2.55268E-04 | -6.6747E-05 | 1.70497E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | Numerical Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 6.84 | mm | 0.0274 | printed | Numerical Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 8.86 | mm | 0.0354 | printed | Numerical Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
