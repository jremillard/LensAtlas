# Zoom lens, 10 elements, 41.635 to 79.203 mm, f/4.03 to 5.97

- lens: US5668668A/embodiment-14
- source: US5668668A
- example: Table 14 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.635 to 79.203
- f_number: 4.03 to 5.97
- half_field_deg: 28.79 to 15.295
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 10
elements with spherical surfaces only. The focal length is 41.635 to 79.203 mm at f/4.03 to 5.97,
with a half field of 28.79 to 15.295 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 41.635 | 4.03 | 28.79 | 25.41124 | 8.50475 | 1.02639 | 49.6773 |
| 2 | 56.864 | 4.81 | 21.12 | 12.32584 | 9.71815 | 11.94699 | 49.67449 |
| 3 | 79.203 | 5.97 | 15.295 | 1.97394 | 11.54295 | 28.37009 | 49.67391 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.4 | 1.6 | 1.6516 / 58.5 | element 1 |
| 2 | 18.7 | 8.3 | air |  |
| 3 | -93.3 | 1.1 | 1.6968 / 55.6 | element 2 |
| 4 | 206.86 | 0.5 | air |  |
| 5 | 31.1 | 3.3 | 1.68893 / 31.1 | element 3 |
| 6 | 80.8811 | d6 | air |  |
| 7 | 27.24 | 3.8 | 1.6228 / 57 | element 4 |
| 8 | -41 | 1 | 1.72342 / 37.9 | element 5 |
| 9 | -176.15 | 1 | air |  |
| 10 | 21.3 | 1 | 1.7552 / 27.6 | element 6 |
| 11 | 15.8899 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 15.36 | 4 | 1.54814 / 45.9 | element 7 |
| 14 | 115.2212 | 1 | air |  |
| 15 | -118.5 | 6 | 1.7495 / 35.2 | element 8 |
| 16 | 15.624 | 1.5 | air |  |
| 17 | 29.5 | 4.5 | 1.67003 / 47.1 | element 9 |
| 18 | -66.4454 | d18 | air |  |
| 19 | 78.2 | 1.5 | 1.64 / 60 | element 10 |
| 20 | 55.1518 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_G1 | focal length of surfaces 1 to 6 |  | -46 | mm | 0.2 | printed | printed ratio |f1|/fw = 1.122 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 41.00, 55.00 and 78.00 as focal lengths; the table gives 41.63, 56.86 and 79.20.
  The table itself is right: the focal lengths of the four lens groups are -46.00, 67.00, 70.00 and
  -300.00, the first is as printed (|f1|/fw = 1.122), and the image stays in place within 0.003 mm.
- For an object at 500 mm the spaces after surfaces 6 and 11 are 30.59858, 17.32515, 7.21035 and
  3.31741, 4.71884, 6.30654.
- US5798871A prints the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.
