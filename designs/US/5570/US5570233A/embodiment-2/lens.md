# Zoom lens, 10 elements, 3 to 30 mm, f/1.78 to 2.52

- lens: US5570233A/embodiment-2
- source: US5570233A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 30
- f_number: 1.78 to 2.52
- half_field_deg: 38 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 10
elements and 3 aspheric surfaces. The focal length is 3 to 30 mm at f/1.78 to 2.52, with a half
field of 38 to 4.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 1.78 | 38 | 0.8 | 13.593 | 7.2 | 2.16 | 0.9 | 1.258145 |
| 2 | 9.487 | not given | 14 | 13.25 | 3.529 | 4.098 | 2.004 | 4.158 | 1.258591 |
| 3 | 30 | 2.52 | 4.5 | 25.013 | 1 | 1.2 | 3.319 | 5.742 | 1.257498 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.7073 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 30.4691 | 4.5491 | 1.60311 / 60.7 | element 2 |
| 3 | -725.2157 | 0.15 | air |  |
| 4 | 27.5499 | 2.7 | 1.60311 / 60.7 | element 3 |
| 5 | 68.1671 | d5 | air |  |
| 6 | 43.536 | 0.8 | 1.6968 / 55.52 | element 4 |
| 7 | 4.7795 | 3.6815 | air |  |
| 8 | -13.8668 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 9.6896 | 2.618 | 1.80518 / 25.43 | element 6 |
| 10 | 35.1743 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 7.0659 | 2.8 | 1.59008 / 61.2 | element 7, asphere |
| 13 | -22.9815 | 0.15 | air |  |
| 14 | 26.1008 | 1.6404 | 1.72 / 50.25 | element 8 |
| 15 | -95.9771 | 0.15 | air |  |
| 16 | 38.8657 | 0.7106 | 1.80518 / 25.43 | element 9 |
| 17 | 6.1862 | d17 | air |  |
| 18 | 9.9051 | 2.9 | 1.59008 / 61.2 | element 10, asphere |
| 19 | -19.2302 | d19 | air |  |
| 20 | infinity | 2.9 | 1.54771 / 62.83 | plate |
| 21 | infinity | 1.6 | 1.52427 / 70.2 | plate |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 0.75 | 1.48749 / 70.2 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.1323E-04 | 1.9758E-06 | -4.9757E-08 | 4.6641E-11 |
| 12 | 0 | -5.8821E-04 | 9.5721E-06 | -1.1022E-06 | 2.0949E-08 |
| 18 | 0 | -2.6826E-04 | 2.8801E-05 | -5.758E-06 | 3.1384E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.012 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.487 | mm | 0.0379 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
