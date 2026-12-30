# Zoom lens, 6 elements, 10.25 to 19.6 mm, f/2.86 to 3.81

- lens: US4993814A/embodiment-1
- source: US4993814A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 19.6
- f_number: 2.86 to 3.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 10.25 to 19.6 mm at f/2.86 to 3.81. The table
gives 3 positions.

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
| 1 | 10.25 | 2.86 | 17.851 | 0.01 | 12.48383 |
| 2 | 14 | 3.24 | 9.344 | 2.753 | 12.48327 |
| 3 | 19.6 | 3.81 | 2.7 | 6.849 | 12.48277 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.347 | 1.4 | 1.713 / 53.93 | element 1 |
| 2 | 9.495 | 2.1 | air |  |
| 3 | 9.67 | 2.6 | 1.80518 / 25.43 | element 2 |
| 4 | 10.806 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 11.244 | 2.9 | 1.781 / 44.55 | element 3 |
| 7 | -28.42 | 1.6 | air |  |
| 8 | -10.653 | 2.7 | 1.7552 / 27.51 | element 4 |
| 9 | 9.541 | 1 | air |  |
| 10 | 18.038 | 3.6 | 1.7725 / 49.77 | element 5 |
| 11 | -10.627 | d11 | air |  |
| 12 | infinity | 7.6 | 1.5168 / 64.12 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
