# Camera lens, 13 elements, 17.34 mm, f/2.8

- lens: US4116536A/table-iii
- source: US4116536A
- example: Table III in text.md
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
| 1 | 35.647 | 2.5 | 1.804 / 46.5 | element 1 |
| 2 | 20.288 | 6.11 | air |  |
| 3 | 41.245 | 2.5 | 1.804 / 46.5 | element 2 |
| 4 | 20.88 | 5.94 | air |  |
| 5 | 39.486 | 5.53 | 1.834 / 37.3 | element 3 |
| 6 | -105.466 | 0.1 | air |  |
| 7 | 29.517 | 1.5 | 1.62 / 60.3 | element 4 |
| 8 | 11.158 | 3.63 | air |  |
| 9 | 97.566 | 1.2 | 1.804 / 46.5 | element 5 |
| 10 | 19.393 | 12.61 | 1.487 / 70.4 | element 6 |
| 11 | -14.625 | 1.02 | air |  |
| 12 | -20.31 | 1.2 | 1.64 / 60.2 | element 7 |
| 13 | 13.872 | 4.27 | 1.62 / 36.3 | element 8 |
| 14 | -48.039 | 2.73 | air |  |
| 15 | 31.169 | 7.98 | 1.613 / 37 | element 9 |
| 16 | -52.351 | 6.8 | 1.805 / 25.5 | element 10 |
| 17 | 52.273 | 1.1 | air |  |
| 18 | -56.801 | 1.2 | 1.805 / 25.5 | element 11 |
| 19 | 32.257 | 4.9 | 1.569 / 63.1 | element 12 |
| 20 | -19.412 | 0.1 | air |  |
| 21 | 167.539 | 3.29 | 1.804 / 46.5 | element 13 |
| 22 | -39.382 | 39.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.34 | mm | 0.0694 | printed | Table III in text.md |
| bf | paraxial focus from the last surface |  | 39.62 | mm | 0.10404 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glasses are printed only in Table I and hold for all six tables.
- For close focus (object at 187.3 mm) the space between the stop and L9 is 0.29.
- The image frame is 24 x 36 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
