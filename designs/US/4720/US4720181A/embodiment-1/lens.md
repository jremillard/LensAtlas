# Zoom lens, 14 elements, 8.6 to 50.4 mm, f/1.23 to 1.43

- lens: US4720181A/embodiment-1
- source: US4720181A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.6 to 50.4
- f_number: 1.23 to 1.43
- half_field_deg: 25.5 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Large aperature ratio zoom lens
system". It has 14 elements with spherical surfaces only. The focal length is 8.6 to 50.4 mm at
f/1.23 to 1.43, with a half field of 25.5 to 4.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 8.6 | 1.23 | 25.5 | 1 | 22.78 | 4.574 | 8.316855 |
| 2 | 20 | not given | not given | 14.734 | 6.139 | 7.48 | 8.317081 |
| 3 | 50.4 | 1.43 | 4.65 | 23.654 | 3.2 | 1.5 | 8.316813 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.522 | 1.6 | 1.80518 / 25.43 | element 1 |
| 2 | 33.291 | 7.8 | 1.5168 / 64.12 | element 2 |
| 3 | -225.05 | 0.1 | air |  |
| 4 | 35.574 | 5.25 | 1.691 / 54.75 | element 3 |
| 5 | 331.979 | d5 | air |  |
| 6 | 1065.109 | 0.8 | 1.7725 / 49.77 | element 4 |
| 7 | 13.142 | 3.5 | air |  |
| 8 | -17.737 | 0.8 | 1.717 / 47.86 | element 5 |
| 9 | 13.217 | 3.8 | 1.80518 / 25.43 | element 6 |
| 10 | -64.206 | d10 | air |  |
| 11 | -29.135 | 0.9 | 1.66998 / 39.23 | element 7 |
| 12 | -425.067 | d12 | air |  |
| 13 | 106.558 | 3.4 | 1.72 / 50.31 | element 8 |
| 14 | -26.686 | 2.5 | air |  |
| 15 | infinity | 4.5 | air | stop |
| 16 | 22.581 | 3.7 | 1.691 / 54.75 | element 9 |
| 17 | -973.434 | 2.8 | air |  |
| 18 | -19.172 | 1.3 | 1.80518 / 25.43 | element 10 |
| 19 | -105.306 | 7.6 | air |  |
| 20 | 47.566 | 4.3 | 1.729 / 53.48 | element 11 |
| 21 | -31.532 | 0.1 | air |  |
| 22 | 23.741 | 1 | 1.76182 / 26.55 | element 12 |
| 23 | 11.655 | 2.2 | air |  |
| 24 | 17.917 | 3.4 | 1.691 / 54.75 | element 13 |
| 25 | -130.248 | 5 | air |  |
| 26 | infinity | 4 | 1.5168 / 64.12 | element 14 |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.6 | mm | 0.0344 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 50.4 | mm | 0.202 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 25 is printed as -130.240 in one of the two tables and as -130.248 in the
  other; the difference does not matter.
- Two numbers of the table are misprints; claim 4 prints the table again with the right ones: the
  radius of surface 4 is 35.574 (not 35.754) and that of surface 23 is 11.655 (not 1.655). The
  F-number is printed as 23; 1.23 is meant.
- The image distance is not printed. The printed total length, 107.0 mm, gives 8.30 mm behind the
  last surface; calculated: 8.32 mm.
- The last plate stands for the filter and face plate of the video camera.
- The printed exit pupil position is -355 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
