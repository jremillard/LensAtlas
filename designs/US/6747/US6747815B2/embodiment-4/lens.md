# Camera lens, 18 elements, 8.29 mm, f/1.44

- lens: US6747815B2/embodiment-4
- source: US6747815B2
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.29
- f_number: 1.44
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus wide-angle lens". It has
18 elements with spherical surfaces only. The focal length is 8.29 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.98 | 2 | 1.8348 / 42.7 | element 1 |
| 2 | 24.65 | 5.31 | air |  |
| 3 | 107.63 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 38.17 | 3.03 | air |  |
| 5 | 218.66 | 1.8 | 1.80099 / 35 | element 3 |
| 6 | 86.38 | 2.23 | air |  |
| 7 | -215.81 | 1.8 | 1.80609 / 40.9 | element 4 |
| 8 | 120.99 | 3.8 | air |  |
| 9 | -195.99 | 5.33 | 1.80439 / 39.6 | element 5 |
| 10 | -33.87 | 5.61 | air |  |
| 11 | -1228.63 | 1.7 | 1.497 / 81.5 | element 6 |
| 12 | 27.92 | 11 | air |  |
| 13 | 175.03 | 7.95 | 1.54072 / 47.2 | element 7 |
| 14 | -16.07 | 1.5 | 1.497 / 81.5 | element 8 |
| 15 | -111.25 | 28.71 | air |  |
| 16 | -32.69 | 1.44 | 1.8348 / 42.7 | element 9 |
| 17 | 23.54 | 4.81 | 1.6668 / 33 | element 10 |
| 18 | -35.97 | 4.69 | air |  |
| 19 | infinity | 22.67 | air | stop |
| 20 | 73.81 | 7.4 | 1.48749 / 70.2 | element 11 |
| 21 | -44.44 | 0.17 | air |  |
| 22 | 200.77 | 1.3 | 1.88299 / 40.7 | element 12 |
| 23 | 31.11 | 7.6 | 1.497 / 81.5 | element 13 |
| 24 | -111.57 | 0.95 | air |  |
| 25 | 90.56 | 1.3 | 1.88299 / 40.7 | element 14 |
| 26 | 41.62 | 5.75 | 1.497 / 81.5 | element 15 |
| 27 | -138.61 | 0.12 | air |  |
| 28 | 37.26 | 6.03 | 1.497 / 81.5 | element 16 |
| 29 | -154.08 | 5 | air |  |
| 30 | infinity | 33 | 1.60859 / 46.4 | element 17 |
| 31 | infinity | 13.2 | 1.5168 / 64.1 | element 18 |
| 32 | infinity | 4.998123 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.29 | mm | 0.0332 | printed | Embodiment 4 in text.md |
| bf_air | distance from the last lens to the image | glass plates counted as thickness divided by index | 39.22 | mm | 0.05 | printed | embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two plates are the color prism and a filter.
- The patent also shows a near focus, reached by moving a rear lens group, but does not print the
  spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
