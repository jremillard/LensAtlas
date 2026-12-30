# Zoom lens, 7 elements, 10.23 to 24.5 mm, f/2.8 to 4.1

- lens: US4993814A/embodiment-14
- source: US4993814A
- example: Embodiment 14 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.23 to 24.5
- f_number: 2.8 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 10.23 to 24.5 mm at f/2.8 to 4.1. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 10.23 | 2.8 | 22.483 | 0.011 | 14.08787 |
| 2 | 14.5 | 3.2 | 12.076 | 3.508 | 14.08938 |
| 3 | 24.5 | 4.1 | 1.9 | 11.699 | 14.09166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.758 | 1.2 | 1.713 / 53.93 | element 1 |
| 2 | 8.825 | 3.1 | air |  |
| 3 | 60.676 | 1.2 | 1.713 | element 2 |
| 4 | 14.5 | 1 | air |  |
| 5 | 11.292 | 2.4 | 1.7552 | element 3 |
| 6 | 19.099 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 11.12 | 3 | 1.78831 | element 4 |
| 9 | -32.933 | 1.6 | air |  |
| 10 | -12.604 | 2.7 | 1.7552 | element 5 |
| 11 | 10.414 | 1.2 | air |  |
| 12 | 23.174 | 2.9 | 1.781 | element 6 |
| 13 | -13.628 | d13 | air |  |
| 14 | infinity | 7.6 | 1.5168 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.23 | mm | 0.0409 | printed | Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 24.5 | mm | 0.098 | printed | Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
