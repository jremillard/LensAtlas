# Zoom lens, 12 elements, 8 to 38 mm, f/2.8 to 4.9

- lens: US6975461B2/embodiment-3
- source: US6975461B2
- example: Embodiment 3, Table 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 38
- f_number: 2.8 to 4.9
- half_field_deg: 31.5 to 6.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 8 to 38 mm at f/2.8 to 4.9, with a half field of 31.5 to 6.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.8 | 31.5 | 0.65 | 22.08 | 6.51 | 3.34 | 0.8075251 |
| 2 | 18 | 3.6 | 14.1 | 8.33 | 10.84 | 13.1 | 1.69 | 0.8033309 |
| 3 | 38 | 4.9 | 6.9 | 12.5 | 2.1 | 21.26 | 1.5 | 0.8082101 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.136 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 17.647 | 3.67 | 1.7725 / 49.6 | element 2 |
| 3 | 360.525 | d3 | air |  |
| 4 | 64.697 | 0.9 | 1.883 / 40.8 | element 3 |
| 5 | 7.593 | 3.31 | air |  |
| 6 | -17.513 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 92.664 | 0.1 | air |  |
| 8 | 19.259 | 2.34 | 1.84666 / 23.8 | element 5 |
| 9 | -57.895 | d9 | air |  |
| 10 | infinity | 0.9 | air | stop |
| 11 | 10.82 | 3.27 | 1.58913 / 61.2 | element 6, asphere |
| 12 | -31.253 | 0.1 | air |  |
| 13 | 13.549 | 2.62 | 1.48749 / 70.2 | element 7 |
| 14 | -14.536 | 1.5 | 1.80518 / 25.4 | element 8 |
| 15 | -46.516 | 0.1 | air |  |
| 16 | 11.836 | 1.5 | 1.801 / 35 | element 9 |
| 17 | 5.581 | d17 | air |  |
| 18 | 23.903 | 2 | 1.58913 / 61.2 | element 10 |
| 19 | infinity | d19 | air |  |
| 20 | infinity | 1.51 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.1 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1 | -4.6858E-05 | 7.3529E-07 | -2.2676E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | Embodiment 3, Table 3 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Embodiment 3, Table 3 in text.md |
| f_3 | focal length | position 3 | 38 | mm | 0.152 | printed | Embodiment 3, Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints fB = 0.00 for all positions. By calculation the image lies 0.8 mm behind the
  last glass at all of them, so it was not compared.
- The patent puts the diaphragm 0.9 mm in front of its surface 10. Here it has a row of its own,
  surface 10, and the numbers of all surfaces behind it are one higher than in the patent.
- K of the aspheric surface is printed with its power of ten torn off (-0.10000 x ... 10^-1). It was
  read as -1.0000: only then do the rays of the full aperture and of the field meet.
- The table was read by an AI from the text of the patent and traced before it was taken.
