# Camera lens, 9 elements, 28.5 mm

- lens: US3975090A/table-3
- source: US3975090A
- example: Table III in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Optigon Research & Development Corporation from the patent "Wide angle objective".
It has 9 elements with spherical surfaces only. The focal length is 28.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 11.5 behind surface 6, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.6 | 5.7 | 1.487 / 70.4 | element 1 |
| 2 | 937.48 | 0.3 | air |  |
| 3 | 28.64 | 2.8 | 1.487 / 70.4 | element 2 |
| 4 | 11.392 | 4.474 | air |  |
| 5 | 28.64 | 2 | 1.517 / 64.2 | element 3 |
| 6 | 15.99 | 13.502 | air |  |
| 7 | 41.45 | 3.2 | 1.689 / 31.2 | element 4 |
| 8 | 840.7 | 3.342 | air |  |
| 9 | -70.75 | 2.164 | 1.805 / 25.5 | element 5 |
| 10 | 106.03 | 1.9 | air |  |
| 11 | -71.649 | 4.549 | 1.804 / 46.5 | element 6 |
| 12 | -21.22 | 4.098 | air |  |
| 13 | 48.14 | 2.7 | 1.741 / 27.8 | element 7 |
| 14 | 35.43 | 1.212 | air |  |
| 15 | 53.96 | 9.159 | 1.639 / 55.5 | element 8 |
| 16 | -20.43 | 2.7 | 1.805 / 25.5 | element 9 |
| 17 | -44.19 | 39.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.13 | printed | Table III in text.md |
| bf | paraxial focus from the last surface |  | 39.2 | mm | 0.15 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- The table is for an object at infinity. For an object at 203 mm the space after surface 12 is 0.10
  mm and the image distance is 43.2 mm.
- The calculated focal length is 28.61 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
