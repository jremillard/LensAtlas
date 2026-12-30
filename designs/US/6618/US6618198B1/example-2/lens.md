# Zoom lens for reflex cameras, 10 elements, 29.04 to 81.87 mm, f/4.1 to 5.9

- lens: US6618198B1/example-2
- source: US6618198B1
- example: Numerical example 2, in text.md
- type: zoom lens for reflex cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.04 to 81.87
- f_number: 4.1 to 5.9
- half_field_deg: 36.7 to 14.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for reflex cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and optical apparatus having image stabilizing function". It has 10 elements and 1
aspheric surface. The focal length is 29.04 to 81.87 mm at f/4.1 to 5.9, with a half field of 36.7
to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.04 | 4.1 | 36.7 | 32.92 | 2.14 | 11.38 | 0 | 40.67076 |
| 2 | 54 | not given | not given | 9.94 | 7.22 | 6.3 | 12.96 | 40.66039 |
| 3 | 81.87 | 5.9 | 14.8 | 1.2 | 12.29 | 1.23 | 25.93 | 40.70671 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.487 | 1.8 | 1.6968 / 55.5 | element 1 |
| 2 | 27.511 | 5.06 | air |  |
| 3 | 307.265 | 1.5 | 1.6968 / 55.5 | element 2 |
| 4 | 26.277 | 1.9 | air |  |
| 5 | 24.934 | 2.73 | 1.84666 / 23.8 | element 3 |
| 6 | 34.627 | d6 | air |  |
| 7 | 25.731 | 1.3 | 1.80518 / 25.4 | element 4 |
| 8 | 15.576 | 5 | 1.55963 / 61.2 | element 5 |
| 9 | -55.177 | 0.15 | air |  |
| 10 | 26.449 | 2 | 1.6968 / 55.5 | element 6 |
| 11 | 89.109 | d11 | air |  |
| 12 | infinity | 1.75 | air | stop |
| 13 | -31.195 | 1.7 | 1.84666 / 23.8 | element 7 |
| 14 | -15.143 | 1.1 | 1.60562 / 43.7 | element 8 |
| 15 | 38.686 | d15 | air |  |
| 16 | 93.992 | 1.3 | 1.84666 / 23.8 | element 9 |
| 17 | 32.153 | 1.6 | air |  |
| 18 | 33.217 | 4 | 1.51633 / 64.1 | element 10 |
| 19 | -39.152 | d19 | air | asphere |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 1.495083E-05 | 7.974152E-08 | -1.602771E-10 | 3.818354E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.04 | mm | 0.116 | printed | Numerical example 2, in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | Numerical example 2, in text.md |
| f_3 | focal length | position 3 | 81.87 | mm | 0.327 | printed | Numerical example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
