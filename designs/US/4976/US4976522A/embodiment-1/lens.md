# Endoscope objective with two focal lengths, 1 and 1.453 mm, field 97.5 to 62.3 degrees

- lens: US4976522A/embodiment-1
- source: US4976522A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

One group moves to change from the wide view to a closer look, and the image stays in its place. By
Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d13 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 14 | 1.339 | 1.193 | 2.53 | 48.75 |
| 2 | 10 | 0.37 | 2.161 | 3.76 | 31.15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.88300 / 40.76 |  |
| 2 | 1.1434 | 1.7933 | air |  |
| 3 | infinity | d3 | air |  |
| 4 | 4.9449 | 0.8 | 1.51633 / 64.15 |  |
| 5 | -4.4637 | 0.1 | air |  |
| 6 | 9.7306 | 0.65 | 1.51633 / 64.15 |  |
| 7 | -8.3496 | 0.1 | air |  |
| 8 | 8.0402 | 1.5 | 1.51633 / 64.15 |  |
| 9 | -2.0253 | 0.5 | 1.84666 / 23.78 |  |
| 10 | -3.7518 | 0.1 | air |  |
| 11 | 4.0828 | 1.8 | 1.51633 / 64.15 |  |
| 12 | -1.7 | 0.5 | 1.84666 / 23.78 |  |
| 13 | -9.0079 | d13 | air |  |
| 14 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 |
| f_2 | focal length | position 2 | 1.453 | mm | 0.004 | printed | Embodiment 1 |
| image_height_1 | image height | position 1, half field 48.75 degrees | 0.78 | mm | 0.0156 | printed | Embodiment 1 |
| image_height_2 | image height | position 2, half field 31.15 degrees | 0.78 | mm | 0.0156 | printed | Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, as traced: the plane where the bundle of glass fibers or the
  image sensor begins.
- The table was read by an AI from the text of the patent and traced before it was taken.
