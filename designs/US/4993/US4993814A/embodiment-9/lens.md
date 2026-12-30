# Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.4

- lens: US4993814A/embodiment-9
- source: US4993814A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 29.4
- f_number: 3 to 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 12.3 to 29.4 mm at f/3 to 4.4. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 12.3 | 3 | 31.505 | 0.01 | 13.11836 |
| 2 | 17 | 3.4 | 17.243 | 4.093 | 13.11716 |
| 3 | 29.4 | 4.4 | 1.5 | 14.864 | 13.11505 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.864 | 1.6 | 1.713 / 53.93 | element 1 |
| 2 | 12.249 | 4 | air |  |
| 3 | -96.64 | 1.6 | 1.713 | element 2 |
| 4 | 20.111 | 1.2 | air |  |
| 5 | 18.159 | 3.6 | 1.683 | element 3 |
| 6 | 781.164 | d6 | air |  |
| 7 | 13.035 | 4 | 1.691 | element 4 |
| 8 | -46.363 | 1.6 | air |  |
| 9 | infinity | 2.4 | air | stop |
| 10 | -11.8 | 3.9 | 1.7552 | element 5 |
| 11 | 11.714 | 1.2 | air |  |
| 12 | 20.092 | 4.1 | 1.781 | element 6 |
| 13 | -14.125 | d13 | air |  |
| 14 | infinity | 15.168 | 1.5168 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.0492 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
