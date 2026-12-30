# Zoom lens, 10 elements, 12.51 to 62.542 mm, f/2

- lens: US4906079A/embodiment-26
- source: US4906079A
- example: Embodiment 26 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.51 to 62.542
- f_number: 2
- half_field_deg: 24.9 to 5.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
1 aspheric surface. The focal length is 12.51 to 62.542 mm at f/2, with a half field of 24.9 to 5.3
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 12.51 | 2 | 24.9 | 1 | 1 | 42.654 | 1.893684 |
| 2 | 27.986 | 2 | not given | 24.422 | 7.141 | 13.091 | 1.925483 |
| 3 | 62.542 | 2 | 5.3 | 40.854 | 0.8 | 3 | 1.890861 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.9237 | 2.2 | 1.80518 / 25.43 | element 1 |
| 2 | 58.0932 | 11.5 | 1.60311 / 60.7 | element 2 |
| 3 | -210.5191 | 0.15 | air |  |
| 4 | 50.512 | 4 | 1.6968 / 55.52 | element 3 |
| 5 | 78.9778 | d5 | air |  |
| 6 | 43.9146 | 1 | 1.7725 / 49.66 | element 4 |
| 7 | 19.0917 | 6 | air |  |
| 8 | -28.6378 | 1 | 1.6968 / 55.52 | element 5 |
| 9 | 64.7065 | d9 | air |  |
| 10 | 41.5028 | 2.2 | 1.84666 / 23.78 | element 6 |
| 11 | 147.4678 | d11 | air |  |
| 12 | infinity | 10 | air | stop |
| 13 | 24.0942 | 3 | 1.7725 / 49.66 | element 7 |
| 14 | 46.1095 | 17.8082 | air | asphere |
| 15 | 662.2276 | 3.7 | 1.7859 / 44.18 | element 8 |
| 16 | -52.2952 | 0.15 | air |  |
| 17 | 40.7902 | 6 | 1.6516 / 58.52 | element 9 |
| 18 | -17.3469 | 1.2 | 1.80518 / 25.43 | element 10 |
| 19 | -84.4448 | 2 | air |  |
| 20 | infinity | 9.8 | 1.51633 / 64.15 |  |
| 21 | infinity | 7.35 | 1.54771 / 62.83 |  |
| 22 | infinity | 1 | 1.51633 / 64.15 |  |
| 23 | infinity | 0.3 | air |  |
| 24 | infinity | 6.2 | 1.60311 / 60.7 |  |
| 25 | infinity | 0.9 | air |  |
| 26 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 6.5593E-06 | 6.142E-08 | 1.6792E-10 | -7.3747E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.51 | mm | 0.05 | printed | Embodiment 26 in text.md |
| f_3 | focal length | position 3 | 62.542 | mm | 0.25 | printed | Embodiment 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
