# Zoom lens that shares its front with the viewfinder, 28.8 to 116.3 mm, embodiment 6

- lens: US5687413A/embodiment-6-photographing
- source: US5687413A
- example: Embodiment 6, photographing optical system, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 116.3
- f_number: 4.8 to 5.8
- half_field_deg: 32.05 to 8.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Camera having short entire length". It has
12 elements and 2 aspheric surfaces. The focal length is 28.8 to 116.3 mm at f/4.8 to 5.8, with a
half field of 32.05 to 8.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.8 | 32.05 | 1.1108 | 20.955 | 3.613 | 15.2963 | 26.738 |
| 2 | 57.9 | 5.3 | 16.35 | 10.4363 | 9.3689 | 1.1889 | 28.7843 | 26.738 |
| 3 | 116.3 | 5.8 | 8.15 | 22.9108 | 1.9822 | 0.5695 | 32.5697 | 26.738 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.9459 | 1.95 | 1.80518 / 25.43 | element 1 |
| 2 | 46.7727 | 5.5 | 1.54771 / 62.83 | element 2 |
| 3 | -187.0984 | 0.1 | air |  |
| 4 | 31.6516 | 4 | 1.48749 / 70.2 | element 3 |
| 5 | 111.827 | d5 | air |  |
| 6 | 140.3216 | 1.5 | 1.816 / 46.62 | element 4 |
| 7 | 13.7791 | 4.2 | air |  |
| 8 | -31.137 | 1.2 | 1.741 / 52.68 | element 5 |
| 9 | 74.0456 | 0.2 | air |  |
| 10 | 26.6144 | 4 | 1.74077 / 27.79 | element 6 |
| 11 | -23.8562 | 1.05 | air |  |
| 12 | -19.4355 | 1.1 | 1.7725 / 49.66 | element 7 |
| 13 | 1861.7989 | d13 | air |  |
| 14 | 19.702 | 5.616 | 1.58913 / 61.18 | element 8, asphere |
| 15 | -24.8156 | 2.127 | air |  |
| 16 | -20.0077 | 1.2 | 1.80518 / 25.43 | element 9 |
| 17 | -85.9798 | 0.3 | air |  |
| 18 | infinity | 15 | 1.51633 / 64.15 | prism with the beam splitter |
| 19 | infinity | d19 | air |  |
| 20 | 58.6304 | 2.661 | 1.48749 / 70.2 | element 10, asphere |
| 21 | -35.073 | d21 | air |  |
| 22 | -32.7121 | 3 | 1.54814 / 45.78 | element 11 |
| 23 | -17.4895 | 0.774 | air |  |
| 24 | -18.7405 | 1.499 | 1.816 / 46.62 | element 12 |
| 25 | -51.1808 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 1.6177 | -3.7456E-05 | -1.5014E-07 | 1.5456E-10 | -1.1587E-11 |
| 20 | 5.5402 | -3.1824E-05 | -1.3337E-09 | -9.2158E-10 | -4.7833E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 6, photographing optical system, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 26.738 | mm | 0.1728 | printed | Embodiment 6, photographing optical system, in text.md |
| f_2 | focal length | position 2 | 57.9 | mm | 0.232 | printed | Embodiment 6, photographing optical system, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.738 | mm | 0.3474 | printed | Embodiment 6, photographing optical system, in text.md |
| f_3 | focal length | position 3 | 116.3 | mm | 0.465 | printed | Embodiment 6, photographing optical system, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 26.738 | mm | 0.6978 | printed | Embodiment 6, photographing optical system, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
