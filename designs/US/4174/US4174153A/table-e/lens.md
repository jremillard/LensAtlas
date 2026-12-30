# Camera lens, 8 elements, 26.9 mm

- lens: US4174153A/table-e
- source: US4174153A
- example: Table E, telephoto position without the added lenses in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Bolex International SA from the patent "Varifocal objective with focal length
adjustment". It has 8 elements with spherical surfaces only. The focal length is 26.9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -160 | 1.5 | 1.782 / 37.09 | element 1 |
| 2 | 35.7 | 10.05 | air |  |
| 3 | 508 | 4 | 1.492 / 54.67 | element 2 |
| 4 | -33.6 | 0.1 | air |  |
| 5 | 31 | 4 | 1.492 / 54.67 | element 3 |
| 6 | -155.6 | 26.38 | air |  |
| 7 | -52.76 | 1 | 1.492 / 54.67 | element 4 |
| 8 | 31.7 | 5 | air |  |
| 9 | infinity | 5 | 1.569 / 56.13 | element 5 |
| 10 | infinity | 1.8 | air |  |
| 11 | infinity | 2.5 | air | stop |
| 12 | 10.98 | 4.3 | 1.72 / 50.41 | element 6 |
| 13 | -87.36 | 0.94 | air |  |
| 14 | -22.2 | 4.77 | 1.728 / 28.41 | element 7 |
| 15 | 8.3 | 1.48 | air |  |
| 16 | 16.2 | 2.9 | 1.72 / 50.41 | element 8 |
| 17 | -16.2 | 12.906 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.9 | mm | 0.108 | printed | Table E, telephoto position without the added lenses in text.md |
| bf | paraxial focus from the last surface |  | 12.906 | mm | 0.06 | printed | Table E, telephoto position without the added lenses in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rows of the prism, the stop and the last three lenses are taken from table C, as the text says.
- The air space in front of the prism is 5 (2 + 1 + 2), the room of the lens that can be swung in.
- The second moving space of the short position is not printed, so only the long position is given.
- The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
