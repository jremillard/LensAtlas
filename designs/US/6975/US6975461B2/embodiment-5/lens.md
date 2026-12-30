# Zoom lens, 11 elements, 8.04 to 37.98 mm, f/2.8 to 4.7

- lens: US6975461B2/embodiment-5
- source: US6975461B2
- example: Embodiment 5, Table 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.04 to 37.98
- f_number: 2.8 to 4.7
- half_field_deg: 31.6 to 6.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 8.04 to 37.98 mm at f/2.8 to 4.7, with a half field of 31.6
to 6.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.04 | 2.8 | 31.6 | 0.6 | 25.1 | 8.44 | 2.56 | 0.7871163 |
| 2 | 18.07 | 3.5 | 14.1 | 10.04 | 12.25 | 13.37 | 2.52 | 0.7889966 |
| 3 | 37.98 | 4.7 | 6.9 | 14.2 | 1.94 | 22.34 | 3.3 | 0.7612526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.813 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 20.678 | 3.58 | 1.6968 / 55.5 | element 2 |
| 3 | 1446.857 | d3 | air |  |
| 4 | 92.353 | 0.9 | 1.883 / 40.8 | element 3 |
| 5 | 8.763 | 3.43 | air |  |
| 6 | -18.852 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 120.327 | 0.36 | air |  |
| 8 | 22.787 | 2.57 | 1.80518 / 25.4 | element 5 |
| 9 | -49.198 | d9 | air |  |
| 10 | infinity | 0.97 | air | stop |
| 11 | 13.052 | 2.83 | 1.58636 / 60.9 | element 6, asphere |
| 12 | -25.146 | 0.1 | air | asphere |
| 13 | 6.656 | 2.8 | 1.497 / 81.6 | element 7 |
| 14 | 11.622 | 1.4 | 1.84666 / 23.8 | element 8 |
| 15 | 4.942 | d15 | air |  |
| 16 | 17.34 | 2.8 | 1.58913 / 61.2 | element 9 |
| 17 | -80.383 | d17 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.1 | element 10 |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.0366E-04 | 3.8203E-07 | -7.0823E-08 |
| 12 | 0 | 1.3116E-05 | 4.1745E-07 | -6.6752E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.04 | mm | 0.0322 | printed | Embodiment 5, Table 5 in text.md |
| f_2 | focal length | position 2 | 18.07 | mm | 0.0723 | printed | Embodiment 5, Table 5 in text.md |
| f_3 | focal length | position 3 | 37.98 | mm | 0.152 | printed | Embodiment 5, Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints fB = 0.00 for all positions. By calculation the image lies 0.8 mm behind the
  last glass at all of them, so it was not compared.
- The patent puts the diaphragm 0.97 mm in front of its surface 10. Here it has a row of its own,
  surface 10, and the numbers of all surfaces behind it are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
