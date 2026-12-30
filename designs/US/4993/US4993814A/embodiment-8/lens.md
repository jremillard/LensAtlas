# Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.5

- lens: US4993814A/embodiment-8
- source: US4993814A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 29.4
- f_number: 3 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 12.3 to 29.4 mm at f/3 to 4.5. The table gives 3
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
| 1 | 12.3 | 3 | 30.471 | 0.01 | 14.54888 |
| 2 | 17 | 3.4 | 16.748 | 4.375 | 14.5483 |
| 3 | 29.4 | 4.5 | 1.6 | 15.89 | 14.54831 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.879 | 1.6 | 1.713 / 53.93 | element 1 |
| 2 | 12.033 | 4 | air |  |
| 3 | -82.43 | 1.6 | 1.713 | element 2 |
| 4 | 19.433 | 1.2 | air |  |
| 5 | 18.2 | 3.6 | 1.683 | element 3 |
| 6 | -654.97 | d6 | air |  |
| 7 | 14.417 | 4.3 | 1.691 | element 4 |
| 8 | -35.141 | 1.6 | air |  |
| 9 | infinity | 2.4 | air | stop |
| 10 | -11.064 | 3.9 | 1.7552 | element 5 |
| 11 | 14.203 | 1.2 | air |  |
| 12 | 26.618 | 4.1 | 1.7885 | element 6 |
| 13 | -13.586 | d13 | air |  |
| 14 | infinity | 15.168 | 1.5168 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.0492 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
