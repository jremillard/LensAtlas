# Zoom lens, 5 elements, 14.3 to 23 mm, f/3.5 to 4.5

- lens: US4993814A/embodiment-18
- source: US4993814A
- example: Embodiment 18 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.3 to 23
- f_number: 3.5 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 5 elements
with spherical surfaces only. The focal length is 14.3 to 23 mm at f/3.5 to 4.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 14.3 | 3.5 | 10.576 | 6.212 | 0.01 | 14.00601 |
| 2 | 17 | 3.7 | 6.835 | 4.625 | 1.596 | 14.00708 |
| 3 | 23 | 4.5 | 3 | 1.1 | 5.122 | 14.00735 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.446 | 1.6 | 1.58913 / 61.11 | element 1 |
| 2 | 12.659 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | 11.616 | 2.7 | 1.85026 | element 2 |
| 5 | -29.135 | 2 | air |  |
| 6 | -9.636 | 2.4 | 1.84666 | element 3 |
| 7 | 11.625 | 1.1 | air |  |
| 8 | 39.921 | 3 | 1.7545 | element 4 |
| 9 | -8.746 | d9 | air |  |
| 10 | infinity | 8 | 1.5168 | element 5 |
| 11 | infinity | d11 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3 | mm | 0.0572 | printed | Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 23 | mm | 0.092 | printed | Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
