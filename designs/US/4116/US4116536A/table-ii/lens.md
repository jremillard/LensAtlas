# Camera lens, 13 elements, 17.34 mm, f/2.8

- lens: US4116536A/table-ii
- source: US4116536A
- example: Table II in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.34
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Wide angle lens". It has 13 elements with
spherical surfaces only. The focal length is 17.34 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.4 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.09 | 2.5 | 1.804 / 46.5 | element 1 |
| 2 | 19.74 | 6.21 | air |  |
| 3 | 39.676 | 2.5 | 1.804 / 46.5 | element 2 |
| 4 | 21.457 | 5.21 | air |  |
| 5 | 41.114 | 5.53 | 1.834 / 37.3 | element 3 |
| 6 | -118.448 | 0.1 | air |  |
| 7 | 28.578 | 1.5 | 1.62 / 60.3 | element 4 |
| 8 | 11.69 | 4 | air |  |
| 9 | 161.824 | 1.2 | 1.804 / 46.5 | element 5 |
| 10 | 16.025 | 12.61 | 1.487 / 70.4 | element 6 |
| 11 | -14.996 | 1.39 | air |  |
| 12 | -23.292 | 1.2 | 1.64 / 60.2 | element 7 |
| 13 | 11.348 | 4.27 | 1.62 / 36.3 | element 8 |
| 14 | -63.269 | 2.64 | air |  |
| 15 | 24.967 | 7.98 | 1.613 / 37 | element 9 |
| 16 | -54.338 | 6.8 | 1.805 / 25.5 | element 10 |
| 17 | 43.169 | 1.07 | air |  |
| 18 | -76.151 | 1.2 | 1.805 / 25.5 | element 11 |
| 19 | 27.065 | 4.9 | 1.569 / 63.1 | element 12 |
| 20 | -20.264 | 0.1 | air |  |
| 21 | 142.684 | 3.29 | 1.804 / 46.5 | element 13 |
| 22 | -40.88 | 39.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.34 | mm | 0.0694 | printed | Table II in text.md |
| bf | paraxial focus from the last surface |  | 39.62 | mm | 0.10404 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glasses are printed only in Table I and hold for all six tables.
- For close focus (object at 184.2 mm) the space between L4 and L5 (surface 8) is 3.34; the text
  says that it starts from 4 mm.
- The image frame is 24 x 36 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
