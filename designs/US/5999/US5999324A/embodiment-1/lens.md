# Camera lens, 7 elements, 6.2 mm, f/4.5

- lens: US5999324A/embodiment-1
- source: US5999324A
- example: Embodiment 1 (table 1) in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Optical system for focusing an object up on an
image surface of a solid-state image device". It has 7 elements with spherical surfaces only. The
focal length is 6.2 mm at f/4.5.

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

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.22 | 0.8 | 1.79952 / 42.24 | element 1 |
| 2 | 23.087 | 0.1 | air |  |
| 3 | 2.476 | 0.4 | 1.7725 / 49.62 | element 2 |
| 4 | 2.961 | 0.25 | air |  |
| 5 | 15.216 | 0.15 | 1.80518 / 25.43 | element 3 |
| 6 | 1.868 | 0.5 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | -1.515 | 0.25 | 1.5834 / 30.23 | element 4 |
| 9 | -1.665 | 0.1 | air |  |
| 10 | 13.547 | 0.65 | 1.6968 / 55.53 | element 5 |
| 11 | -4.548 | 0.5 | air |  |
| 12 | infinity | 3.6 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | 0.8 | 1.7545 / 51.57 | element 7 |
| 15 | -10.87 | 0.300398 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Embodiment 1 (table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two pieces are a low pass filter and a cover lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
