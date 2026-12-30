# Camera lens, 17 elements, 8.33 mm, f/1.44

- lens: US6747815B2/embodiment-2
- source: US6747815B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.33
- f_number: 1.44
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus wide-angle lens". It has
17 elements with spherical surfaces only. The focal length is 8.33 mm at f/1.44.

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
| 1 | 42.74 | 2.01 | 1.8348 / 42.7 | element 1 |
| 2 | 25.95 | 6.24 | air |  |
| 3 | 98.48 | 1.91 | 1.804 / 46.6 | element 2 |
| 4 | 34.93 | 4.04 | air |  |
| 5 | 1581.61 | 1.8 | 1.80609 / 40.9 | element 3 |
| 6 | 66.98 | 7.53 | air |  |
| 7 | -125.37 | 4.86 | 1.80439 / 39.6 | element 4 |
| 8 | -35.98 | 6.58 | air |  |
| 9 | 164.54 | 1.7 | 1.497 / 81.5 | element 5 |
| 10 | 29.37 | 6.51 | air |  |
| 11 | -4385.71 | 8.17 | 1.54814 / 45.8 | element 6 |
| 12 | -16.22 | 1.88 | 1.497 / 81.5 | element 7 |
| 13 | -115.13 | 24.7 | air |  |
| 14 | -30.36 | 1.8 | 1.8348 / 42.7 | element 8 |
| 15 | 21.8 | 6.12 | 1.6727 / 32.1 | element 9 |
| 16 | -39.81 | 6.77 | air |  |
| 17 | infinity | 22 | air | stop |
| 18 | 81.13 | 8.35 | 1.48749 / 70.2 | element 10 |
| 19 | -47.34 | 0.64 | air |  |
| 20 | 165.62 | 1.9 | 1.88299 / 40.7 | element 11 |
| 21 | 35.11 | 7.13 | 1.497 / 81.5 | element 12 |
| 22 | -98.31 | 1 | air |  |
| 23 | 89.92 | 1.9 | 1.88299 / 40.7 | element 13 |
| 24 | 36.91 | 6.11 | 1.497 / 81.5 | element 14 |
| 25 | -123.2 | 0.12 | air |  |
| 26 | 35.97 | 5.71 | 1.497 / 81.5 | element 15 |
| 27 | -221.23 | 5 | air |  |
| 28 | infinity | 33 | 1.60859 / 46.4 | element 16 |
| 29 | infinity | 13.2 | 1.5168 / 64.1 | element 17 |
| 30 | infinity | 5.496132 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.33 | mm | 0.0333 | printed | Embodiment 2 in text.md |
| bf_air | distance from the last lens to the image | glass plates counted as thickness divided by index | 39.71 | mm | 0.05 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two plates are the color prism and a filter.
- The patent also shows a near focus, reached by moving a rear lens group, but does not print the
  spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
