# Camera lens, 17 elements, 8.28 mm, f/1.44

- lens: US6747815B2/embodiment-1
- source: US6747815B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.28
- f_number: 1.44
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus wide-angle lens". It has
17 elements with spherical surfaces only. The focal length is 8.28 mm at f/1.44.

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
| 1 | 46.86 | 2.01 | 1.8348 / 42.7 | element 1 |
| 2 | 26.06 | 6.11 | air |  |
| 3 | 95.63 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 38.07 | 3.77 | air |  |
| 5 | -21696.15 | 1.8 | 1.80609 / 40.9 | element 3 |
| 6 | 80.23 | 4.81 | air |  |
| 7 | -82.3 | 5.05 | 1.80439 / 39.6 | element 4 |
| 8 | -34.28 | 6.67 | air |  |
| 9 | -445.23 | 1.69 | 1.497 / 81.5 | element 5 |
| 10 | 35.7 | 12.1 | air |  |
| 11 | 741.58 | 8.08 | 1.54814 / 45.8 | element 6 |
| 12 | -16.76 | 2.13 | 1.497 / 81.5 | element 7 |
| 13 | -70.68 | 20.76 | air |  |
| 14 | -29.27 | 1.5 | 1.8348 / 42.7 | element 8 |
| 15 | 20.48 | 6.19 | 1.6727 / 32.1 | element 9 |
| 16 | -40.17 | 8.58 | air |  |
| 17 | infinity | 23.21 | air | stop |
| 18 | 81.82 | 6.95 | 1.48749 / 70.2 | element 10 |
| 19 | -48.68 | 0.47 | air |  |
| 20 | 193.49 | 1.88 | 1.88299 / 40.7 | element 11 |
| 21 | 37.07 | 6.93 | 1.497 / 81.5 | element 12 |
| 22 | -97.35 | 0.99 | air |  |
| 23 | 84.52 | 1.9 | 1.88299 / 40.7 | element 13 |
| 24 | 35.13 | 6.33 | 1.497 / 81.5 | element 14 |
| 25 | -115.53 | 0.12 | air |  |
| 26 | 36.88 | 5.6 | 1.497 / 81.5 | element 15 |
| 27 | -222.2 | 5 | air |  |
| 28 | infinity | 33 | 1.60859 / 46.4 | element 16 |
| 29 | infinity | 13.2 | 1.5168 / 64.1 | element 17 |
| 30 | infinity | 5.499226 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.28 | mm | 0.0331 | printed | Embodiment 1 in text.md |
| bf_air | distance from the last lens to the image | glass plates counted as thickness divided by index | 39.72 | mm | 0.05 | printed | embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two plates are the color prism and a filter.
- The patent also shows a near focus, reached by moving a rear lens group, but does not print the
  spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
