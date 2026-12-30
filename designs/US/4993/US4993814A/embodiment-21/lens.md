# Zoom lens, 6 elements, 13.2 to 25.7 mm, f/2.8 to 3.8

- lens: US4993814A/embodiment-21
- source: US4993814A
- example: Embodiment 21 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.2 to 25.7
- f_number: 2.8 to 3.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 13.2 to 25.7 mm at f/2.8 to 3.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d10 | d13 |
|---|---|---|---|---|---|
| 1 | 13.2 | 2.8 | 18.024 | 1.5 | 5.722676 |
| 2 | 17 | 3.1 | 10.338 | 3.798 | 5.72241 |
| 3 | 25.7 | 3.8 | 1.3 | 9.058 | 5.72295 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.395 | 1.5 | 1.713 / 53.93 | element 1 |
| 2 | 10.609 | 2.4 | air |  |
| 3 | 10.67 | 3.1 | 1.80518 / 25.43 | element 2 |
| 4 | 12.427 | d4 | air |  |
| 5 | 10.743 | 2.9 | 1.78831 / 47.32 | element 3 |
| 6 | -37.274 | 1.6 | air |  |
| 7 | -10.945 | 1.7 | 1.74 / 28.26 | element 4 |
| 8 | 11.462 | 1.2 | air |  |
| 9 | 40.006 | 2.6 | 1.78831 / 47.32 | element 5 |
| 10 | -10.924 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | infinity | 15.168 | 1.5168 / 64.12 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.2 | mm | 0.0528 | printed | Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 25.7 | mm | 0.103 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
