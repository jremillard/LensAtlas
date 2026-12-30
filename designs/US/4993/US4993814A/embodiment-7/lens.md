# Zoom lens, 7 elements, 9.2 to 22 mm, f/3 to 4.4

- lens: US4993814A/embodiment-7
- source: US4993814A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2 to 22
- f_number: 3 to 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 9.2 to 22 mm at f/3 to 4.4. The table gives 3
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
| 1 | 9.2 | 3 | 25.734 | 0.01 | 8.443427 |
| 2 | 13.5 | 3.4 | 12.358 | 3.999 | 8.443355 |
| 3 | 22 | 4.4 | 1.3 | 11.884 | 8.444326 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.534 | 1.3 | 1.713 / 53.93 | element 1 |
| 2 | 9.432 | 3.1 | air |  |
| 3 | -53.092 | 1.3 | 1.713 | element 2 |
| 4 | 15.904 | 1 | air |  |
| 5 | 14.189 | 3.1 | 1.60565 | element 3 |
| 6 | -86.284 | d6 | air |  |
| 7 | 9.987 | 3.7 | 1.6405 | element 4 |
| 8 | -26.567 | 1.3 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | -8.128 | 3.2 | 1.7569 | element 5 |
| 11 | 9.899 | 0.9 | air |  |
| 12 | 17.197 | 3.3 | 1.7885 | element 6 |
| 13 | -10.527 | d13 | air |  |
| 14 | infinity | 15.168 | 1.516 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2 | mm | 0.0368 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 22 | mm | 0.088 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
