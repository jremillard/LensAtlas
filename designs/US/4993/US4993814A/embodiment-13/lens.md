# Zoom lens, 7 elements, 12.2 to 29.7 mm, f/2.8 to 4.5

- lens: US4993814A/embodiment-13
- source: US4993814A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.2 to 29.7
- f_number: 2.8 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 12.2 to 29.7 mm at f/2.8 to 4.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 12.2 | 2.8 | 28.776 | 0.01 | 11.90238 |
| 2 | 17 | 3.3 | 15.705 | 3.721 | 11.90255 |
| 3 | 29.7 | 4.5 | 1.5 | 13.54 | 11.90176 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.577 | 1.6 | 1.713 / 53.93 | element 1 |
| 2 | 12.957 | 4.1 | air |  |
| 3 | 510.921 | 1.6 | 1.713 | element 2 |
| 4 | 20.693 | 1.3 | air |  |
| 5 | 17.231 | 3.5 | 1.683 | element 3 |
| 6 | 42.614 | d6 | air |  |
| 7 | 12.103 | 4.1 | 1.6975 | element 4 |
| 8 | -38.773 | 1.9 | air |  |
| 9 | -14.096 | 3.1 | 1.7569 | element 5 |
| 10 | 11.953 | 1.1 | air |  |
| 11 | 23.615 | 3.6 | 1.7725 | element 6 |
| 12 | -14.777 | 0.9 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | infinity | 15.168 | 1.5168 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.2 | mm | 0.0488 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 29.7 | mm | 0.119 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints N_7 = 1.69570. It is 1.69750 (two digits exchanged): with it all three focal
  lengths follow within 0.01 % and the image stays in place, as printed they are 0.4 to 0.6 % too
  long.
- The table was read by an AI from the text of the patent and traced before it was taken.
