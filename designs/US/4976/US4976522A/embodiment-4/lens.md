# Endoscope objective with two focal lengths, 2.265 and 3.672 mm, field 85 to 45.8 degrees

- lens: US4976522A/embodiment-4
- source: US4976522A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 8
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
- Stop: surface 4.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d8 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 16 | 3.06 | 0.7 | 5.45 | 42.5 |
| 2 | 12 | 0.5 | 3.26 | 9.62 | 22.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.88300 / 40.78 |  |
| 2 | 3.447 | 0.55 | air |  |
| 3 | infinity | 5.15 | 1.80610 / 40.95 |  |
| 4 | infinity | d4 | air |  |
| 5 | 7.259 | 1.3 | 1.56873 / 63.16 |  |
| 6 | -7.259 | 0.1 | air |  |
| 7 | infinity | 0.9 | 1.56873 / 63.16 |  |
| 8 | -6.163 | d8 | air |  |
| 9 | 12.639 | 1.8 | 1.51633 / 64.15 |  |
| 10 | -2.598 | 0.7 | 1.84666 / 23.78 |  |
| 11 | -8.314 | 0.15 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.15 |  |
| 13 | infinity | 2.76 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.15 |  |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.265 | mm | 0.00906 | printed | Embodiment 4 |
| f_2 | focal length | position 2 | 3.672 | mm | 0.00906 | printed | Embodiment 4 |
| image_height_1 | image height | position 1, half field 42.5 degrees | 1.6 | mm | 0.032 | printed | Embodiment 4 |
| image_height_2 | image height | position 2, half field 22.9 degrees | 1.6 | mm | 0.032 | printed | Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, as traced: the plane where the bundle of glass fibers or the
  image sensor begins. It lies 0.03 behind it here.
- The table was read by an AI from the text of the patent and traced before it was taken.
