# Camera lens, 13 elements, 17.34 mm, f/2.8

- lens: US4116536A/table-v
- source: US4116536A
- example: Table V in text.md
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
- Stop: 0.75 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.687 | 2.5 | 1.804 / 46.5 | element 1 |
| 2 | 20.59 | 6.32 | air |  |
| 3 | 44.147 | 2.5 | 1.804 / 46.5 | element 2 |
| 4 | 22.138 | 7.47 | air |  |
| 5 | 41.27 | 5.1 | 1.834 / 37.3 | element 3 |
| 6 | -99.692 | 0.1 | air |  |
| 7 | 29.488 | 1.5 | 1.62 / 60.3 | element 4 |
| 8 | 11.914 | 3.59 | air |  |
| 9 | 121.772 | 1.2 | 1.804 / 46.5 | element 5 |
| 10 | 15.49 | 13.27 | 1.487 / 70.4 | element 6 |
| 11 | -15.184 | 1.65 | air |  |
| 12 | -20.452 | 1.2 | 1.64 / 60.2 | element 7 |
| 13 | 11.716 | 4.1 | 1.62 / 36.3 | element 8 |
| 14 | -50.477 | 1.5 | air |  |
| 15 | 22.659 | 7.38 | 1.613 / 37 | element 9 |
| 16 | -43.247 | 6.13 | 1.805 / 25.5 | element 10 |
| 17 | 36.689 | 1.57 | air |  |
| 18 | -212.451 | 1.2 | 1.805 / 25.5 | element 11 |
| 19 | 23.915 | 4.86 | 1.569 / 63.1 | element 12 |
| 20 | -20.039 | 0.1 | air |  |
| 21 | 422.791 | 2.95 | 1.804 / 46.5 | element 13 |
| 22 | -41.575 | 39.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.34 | mm | 0.0694 | printed | Table V in text.md |
| bf | paraxial focus from the last surface |  | 39.62 | mm | 0.10404 | printed | Table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glasses are printed only in Table I and hold for all six tables.
- For close focus (object at 183.7 mm) the space between L10 and L11 (surface 17) is 0.79.
- The image frame is 24 x 36 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
