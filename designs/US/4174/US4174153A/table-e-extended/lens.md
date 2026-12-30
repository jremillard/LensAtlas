# Camera lens, 10 elements, 34.5 mm

- lens: US4174153A/table-e-extended
- source: US4174153A
- example: Table E, longest focal length, with both added lenses in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Bolex International SA from the patent "Varifocal objective with focal length
adjustment". It has 10 elements with spherical surfaces only. The focal length is 34.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -160 | 1.5 | 1.782 / 37.09 | element 1 |
| 2 | 35.7 | 4 | air |  |
| 3 | 20 | 1.5 | 1.492 / 54.67 | element 2 |
| 4 | 24.7 | 4.5 | air |  |
| 5 | 508 | 4 | 1.492 / 54.67 | element 3 |
| 6 | -33.6 | 0.1 | air |  |
| 7 | 31 | 4 | 1.492 / 54.67 | element 4 |
| 8 | -155.6 | 26.38 | air |  |
| 9 | -52.76 | 1 | 1.492 / 54.67 | element 5 |
| 10 | 31.7 | 2 | air |  |
| 11 | infinity | 1 | 1.492 / 54.67 | element 6 |
| 12 | 48 | 2 | air |  |
| 13 | infinity | 5 | 1.569 / 56.13 | element 7 |
| 14 | infinity | 1.8 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 10.98 | 4.3 | 1.72 / 50.41 | element 8 |
| 17 | -87.36 | 0.94 | air |  |
| 18 | -22.2 | 4.77 | 1.728 / 28.41 | element 9 |
| 19 | 8.3 | 1.48 | air |  |
| 20 | 16.2 | 2.9 | 1.72 / 50.41 | element 10 |
| 21 | -16.2 | 12.906 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.5 | mm | 0.138 | printed | Table E, longest focal length, with both added lenses in text.md |
| bf | paraxial focus from the last surface |  | 12.906 | mm | 0.06 | printed | Table E, longest focal length, with both added lenses in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rows of the prism, the stop and the last three lenses are taken from table C, as the text says.
- The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
