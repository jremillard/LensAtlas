# Zoom lens that shares its front with the viewfinder, 28.8 to 116.3 mm, embodiment 4

- lens: US5687413A/embodiment-4-photographing
- source: US5687413A
- example: Embodiment 4, photographing optical system, in text.md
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.8 | 32.05 | 1.4321 | 21.369 | 7.9972 | 18.7033 | 26.992 |
| 2 | 57.9 | 5.3 | 16.25 | 11.5122 | 10.6785 | 6.6835 | 29.3543 | 26.992 |
| 3 | 116.3 | 5.8 | 8.15 | 22.4004 | 2.4752 | 6.3593 | 33.8205 | 26.992 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.4456 | 1.95 | 1.80518 / 25.43 | element 1 |
| 2 | 43.4196 | 5.5 | 1.54771 / 62.83 | element 2 |
| 3 | -213.7532 | 0.1 | air |  |
| 4 | 31.3075 | 4 | 1.48749 / 70.2 | element 3 |
| 5 | 122.1096 | d5 | air |  |
| 6 | 175.9715 | 1.5 | 1.816 / 46.62 | element 4 |
| 7 | 13.3064 | 4.2 | air |  |
| 8 | -41.8832 | 1.2 | 1.741 / 52.68 | element 5 |
| 9 | 39.6186 | 0.2 | air |  |
| 10 | 22.5832 | 4 | 1.74077 / 27.79 | element 6 |
| 11 | -25.938 | 0.821 | air |  |
| 12 | -20.5061 | 1.1 | 1.7725 / 49.66 | element 7 |
| 13 | -1236.8753 | d13 | air |  |
| 14 | 17.4722 | 4.955 | 1.55963 / 61.17 | element 8, asphere |
| 15 | -29.1089 | 1.4 | air |  |
| 16 | -20.1868 | 1.2 | 1.78472 / 25.68 | element 9 |
| 17 | -78.2748 | d17 | air |  |
| 18 | -865.7039 | 2.342 | 1.48749 / 70.2 | element 10, asphere |
| 19 | -22.1048 | d19 | air |  |
| 20 | -28.8007 | 2.7 | 1.53172 / 48.9 | element 11 |
| 21 | -16.6629 | 0.299 | air |  |
| 22 | -18.3409 | 1.499 | 1.804 / 46.57 | element 12 |
| 23 | -44.2389 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 1.5687 | -3.9066E-05 | -2.2909E-07 | -9.204E-11 | -1.2108E-11 |
| 18 | 5.5404 | -5.0437E-05 | -1.2402E-07 | -2.5021E-10 | -6.8127E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 4, photographing optical system, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 26.992 | mm | 0.1728 | printed | Embodiment 4, photographing optical system, in text.md |
| f_2 | focal length | position 2 | 57.9 | mm | 0.232 | printed | Embodiment 4, photographing optical system, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.992 | mm | 0.3474 | printed | Embodiment 4, photographing optical system, in text.md |
| f_3 | focal length | position 3 | 116.3 | mm | 0.465 | printed | Embodiment 4, photographing optical system, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 26.992 | mm | 0.6978 | printed | Embodiment 4, photographing optical system, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
