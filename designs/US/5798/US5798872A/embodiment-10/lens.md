# Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.2

- lens: US5798872A/embodiment-10
- source: US5798872A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 14.4
- f_number: 2.8 to 4.2
- half_field_deg: 35.1 to 12.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
1 aspheric surface. The focal length is 4.8 to 14.4 mm at f/2.8 to 4.2, with a half field of 35.1 to
12.3 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d16 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 35.1 | 1.39433 | 10.65401 | 9.16699 | 1.11173 | -0.0001456539 |
| 2 | 8.31 | 3.07 | 20.7 | 7.48045 | 4.56789 | 6.29425 | 3.98447 | -0.0003707339 |
| 3 | 14.4 | 4.2 | 12.3 | 10.04622 | 2.00212 | 1.5 | 8.77872 | -0.001363599 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.7134 | 3 | 1.51633 / 64.15 | element 1 |
| 2 | -687.1405 | d2 | air |  |
| 3 | 20.4521 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 6.2487 | 4.1029 | air |  |
| 5 | -12.5841 | 1 | 1.48749 / 70.21 | element 3 |
| 6 | 11.4821 | 1.8 | 1.84666 / 23.78 | element 4 |
| 7 | 24.9471 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 21.612 | 1.5 | 1.51633 / 64.15 | element 5 |
| 10 | 79.6944 | d10 | air |  |
| 11 | 8.9316 | 2.9722 | 1.6968 / 55.53 | element 6 |
| 12 | 70.0748 | 0.7855 | air |  |
| 13 | -30.9127 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 16.6505 | 0.5284 | air |  |
| 15 | 21.2083 | 3 | 1.713 / 53.84 | element 8, asphere |
| 16 | -11.0045 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.15 | element 9 |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 2.1 | 1.51633 / 64.15 | element 10 |
| 20 | infinity | 4.22 | 1.617 / 62.8 | element 11 |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.15 | element 12 |
| 23 | infinity | 2.5653 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -4.5208E-04 | -1.4652E-06 | -1.0836E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0192 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text also prints spaces for near object distances; they are not given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
