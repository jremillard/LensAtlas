# Zoom lens, 6 elements, 13.3 to 25.5 mm, f/2.86 to 3.83

- lens: US4993814A/embodiment-3
- source: US4993814A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.3 to 25.5
- f_number: 2.86 to 3.83
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 13.3 to 25.5 mm at f/2.86 to 3.83. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 13.3 | 2.86 | 21.814 | 0.01 | 10.59872 |
| 2 | 17 | 3.16 | 13.301 | 2.56 | 10.59913 |
| 3 | 25.5 | 3.83 | 3.1 | 8.419 | 10.59956 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.287 | 1.6 | 1.713 / 53.93 | element 1 |
| 2 | 10.547 | 2.7 | air |  |
| 3 | 11.314 | 2.8 | 1.80518 / 25.43 | element 2 |
| 4 | 13.803 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 13.351 | 3.3 | 1.781 / 44.55 | element 3 |
| 7 | -26.964 | 2 | air |  |
| 8 | -12.045 | 3.5 | 1.7552 / 27.51 | element 4 |
| 9 | 12.971 | 1.2 | air |  |
| 10 | 28.513 | 3.7 | 1.7725 / 49.77 | element 5 |
| 11 | -13.749 | d11 | air |  |
| 12 | infinity | 15.168 | 1.5168 / 64.12 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.3 | mm | 0.0532 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 25.5 | mm | 0.102 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
