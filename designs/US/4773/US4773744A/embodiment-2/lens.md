# Zoom lens, 11 elements, 39.7 to 101 mm, f/4.66 to 6.3

- lens: US4773744A/embodiment-2
- source: US4773744A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.7 to 101
- f_number: 4.66 to 6.3
- half_field_deg: 28.59 to 12.09
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system with a high
zooming ratio". It has 11 elements and 1 aspheric surface. The focal length is 39.7 to 101 mm at
f/4.66 to 6.3, with a half field of 28.59 to 12.09 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 39.7 | 4.66 | 28.59 | 3.689 | 18.101 | 10.28138 |
| 2 | 63.37 | not given | not given | 10.743 | 9.229 | 29.95132 |
| 3 | 101 | 6.3 | 12.09 | 15.773 | 2.637 | 60.2844 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.6816 | 1.5 | 1.834 / 37.16 | element 1 |
| 2 | 33.1266 | 1.1 | air |  |
| 3 | 40.4902 | 3.48 | 1.617 / 62.79 | element 2 |
| 4 | 265.0133 | 0.2 | air |  |
| 5 | 29.1601 | 5.2 | 1.51633 / 64.15 | element 3 |
| 6 | -98.4163 | d6 | air |  |
| 7 | -33.5563 | 1.3 | 1.7725 / 49.66 | element 4 |
| 8 | 21.4788 | 0.8 | air |  |
| 9 | 29.3344 | 2.51 | 1.80518 / 25.43 | element 5 |
| 10 | -202.5157 | 9.8233 | air |  |
| 11 | infinity | 1.9126 | air | stop |
| 12 | -140.9364 | 2.8 | 1.62004 / 36.25 | element 6 |
| 13 | -29.7929 | 0.1 | air |  |
| 14 | 26.338 | 4 | 1.58904 / 53.2 | element 7 |
| 15 | -26.3893 | 1.15 | air |  |
| 16 | -20.339 | 1.618 | 1.74 / 28.29 | element 8 |
| 17 | 27.7863 | 2.362 | air |  |
| 18 | 58.0692 | 3.29 | 1.56873 / 63.16 | element 9 |
| 19 | -19.7462 | d19 | air |  |
| 20 | -33.4189 | 3.297 | 1.78472 / 25.68 | element 10 |
| 21 | -18.2086 | 1.5068 | air | asphere |
| 22 | -17.1355 | 1.6 | 1.7725 / 49.66 | element 11 |
| 23 | 125.4196 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -3.0556E-08 | -6.2359E-09 | -3.4506E-11 | 7.3479E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.7 | mm | 0.159 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 63.37 | mm | 0.253 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
