# Zoom lens, embodiment 3

- lens: US5793534A/embodiment-3
- source: US5793534A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.016 to 57.577
- f_number: 2.9 to 5.67
- half_field_deg: 37.28 to 20.66
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Fast wide angle zoom lens". It
has 11 elements and 2 aspheric surfaces. The focal length is 29.016 to 57.577 mm at f/2.9 to 5.67,
with a half field of 37.28 to 20.66 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 29.016 | 2.9 | 37.28 | 7.3238 | 8.9902 | 6.517 |
| 2 | 57.577 | 5.67 | 20.66 | 1 | 1.4935 | 35.367 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1700.958 | 1.5 | 1.69968 / 34.92 | element 1 |
| 2 | 22.085 | 1.94 | air |  |
| 3 | 31.806 | 3.09 | 1.84666 / 23.78 | element 2 |
| 4 | -529.687 | d4 | air |  |
| 5 | 24.852 | 4.5 | 1.58913 / 61.25 | element 3 |
| 6 | -12.191 | 2.46 | 1.8061 / 40.73 | element 4 |
| 7 | 32.887 | 1.5 | air | asphere |
| 8 | infinity | 1.38 | air | stop |
| 9 | -40.56 | 1.16 | 1.80518 / 25.46 | element 5 |
| 10 | -68.71 | 0.13 | air |  |
| 11 | -62.244 | 1.49 | 1.702 / 40.2 | element 6 |
| 12 | -19.435 | 0.52 | air |  |
| 13 | 90.203 | 2 | 1.84666 / 23.78 | element 7 |
| 14 | 30.681 | 4.97 | 1.72916 / 54.67 | element 8 |
| 15 | -19.461 | d15 | air | asphere |
| 16 | -64.563 | 2.5 | 1.84666 / 23.78 | element 9 |
| 17 | -26.336 | 0.77 | air |  |
| 18 | -67.388 | 1.5 | 1.8045 / 39.64 | element 10 |
| 19 | 53.23 | 6.07 | air |  |
| 20 | -14.13 | 1.56 | 1.8042 / 46.5 | element 11 |
| 21 | -43.836 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -53.2781649861 | 2.242320729734E-04 | -3.550688514092E-06 | 6.18455124583E-08 | -5.402275794954E-10 |
| 15 | -4.107735282 | -6.44580748054E-05 | 5.146262421728E-08 | 3.599939226604E-10 | 9.369256125103E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.016 | mm | 0.116 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.517 | mm | 0.174096 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 57.577 | mm | 0.23 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.367 | mm | 0.345462 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
