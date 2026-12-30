# Projection lens, 9 elements, 69 mm, f/2.5

- lens: US7529040B2/embodiment-2
- source: US7529040B2
- example: Embodiment 2 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 69
- f_number: 2.5
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Schneider Kreuznach for a projector. The rows run from the screen side to the
display. It has 9 elements with spherical surfaces only. The focal length is 69 mm at f/2.5, with a
half field of 14.6 degrees. The last block of glass stands for the prism and the cover glass of the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 489.067 | 7.5 | 1.744 / 44.9 | element 1 |
| 2 | 76.083 | 17.565 | air |  |
| 3 | -65.74 | 7.5 | 1.7552 / 27.6 | element 2 |
| 4 | 166.123 | 4.232 | air |  |
| 5 | -1167.668 | 24 | 1.7552 / 27.6 | element 3 |
| 6 | -95.446 | 0.992 | air |  |
| 7 | 191.825 | 23 | 1.6584 / 50.9 | element 4 |
| 8 | -101.162 | 132.991 | air |  |
| 9 | infinity | 19.359 | air | stop |
| 10 | -79.551 | 24.881 | 1.6727 / 32.3 | element 5 |
| 11 | 92.129 | 7.145 | air |  |
| 12 | 107.711 | 13.349 | 1.6584 / 50.9 | element 6 |
| 13 | -108.508 | 25.694 | air |  |
| 14 | 448.856 | 6 | 1.6204 / 60.3 | element 7 |
| 15 | 56.51 | 17 | 1.497 / 81.6 | element 8 |
| 16 | -133.601 | 0.2 | air |  |
| 17 | 107.738 | 9.199 | 1.497 / 81.6 | element 9 |
| 18 | -409.37 | 17 | air |  |
| 19 | infinity | 116.5 | 1.5168 / 64.2 | glass block or cover glass |
| 20 | infinity | 3 | 1.5085 / 61.2 | glass block or cover glass |
| 21 | infinity | 0.3237614 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69 | mm | 0.276 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is traced with a screen far away. The printed last space of 0.522 mm fits a screen about
  24 m away.
- The claims print the same table without the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.
