# Camera lens, 17 elements, 8.49 mm, f/1.44

- lens: US6747815B2/embodiment-3
- source: US6747815B2
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.49
- f_number: 1.44
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus wide-angle lens". It has
17 elements with spherical surfaces only. The focal length is 8.49 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.25 | 2 | 1.8348 / 42.7 | element 1 |
| 2 | 26.95 | 5.33 | air |  |
| 3 | 71.99 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 39.18 | 3.75 | air |  |
| 5 | 2099.74 | 1.8 | 1.80609 / 40.9 | element 3 |
| 6 | 84.46 | 4.19 | air |  |
| 7 | -103.98 | 4.81 | 1.80439 / 39.6 | element 4 |
| 8 | -37.24 | 7 | air |  |
| 9 | -558.12 | 2.09 | 1.497 / 81.5 | element 5 |
| 10 | 29.6 | 8.78 | air |  |
| 11 | -335.02 | 7.55 | 1.54814 / 45.8 | element 6 |
| 12 | -16.11 | 1.57 | 1.497 / 81.5 | element 7 |
| 13 | -79.17 | 23.87 | air |  |
| 14 | -31.17 | 1.67 | 1.8348 / 42.7 | element 8 |
| 15 | 22.37 | 6.26 | 1.6727 / 32.1 | element 9 |
| 16 | -34.98 | 8.16 | air |  |
| 17 | infinity | 23.31 | air | stop |
| 18 | 79.96 | 8.72 | 1.48749 / 70.2 | element 10 |
| 19 | -49.51 | 0.96 | air |  |
| 20 | 207.36 | 1.9 | 1.88299 / 40.7 | element 11 |
| 21 | 35.63 | 7.07 | 1.497 / 81.5 | element 12 |
| 22 | -96.13 | 1 | air |  |
| 23 | 103.08 | 1.9 | 1.88299 / 40.7 | element 13 |
| 24 | 38.77 | 6.08 | 1.497 / 81.5 | element 14 |
| 25 | -104.45 | 0.12 | air |  |
| 26 | 35.85 | 5.9 | 1.497 / 81.5 | element 15 |
| 27 | -234.14 | 5 | air |  |
| 28 | infinity | 33 | 1.60859 / 46.4 | element 16 |
| 29 | infinity | 13.2 | 1.5168 / 64.1 | element 17 |
| 30 | infinity | 5.355565 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.49 | mm | 0.034 | printed | Embodiment 3 in text.md |
| bf_air | distance from the last lens to the image | glass plates counted as thickness divided by index | 39.57 | mm | 0.05 | printed | embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two plates are the color prism and a filter.
- The patent also shows a near focus, reached by moving a rear lens group, but does not print the
  spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
