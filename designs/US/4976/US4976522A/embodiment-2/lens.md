# Endoscope objective with two focal lengths, 1 and 1.312 mm, field 98.8 to 67.9 degrees

- lens: US4976522A/embodiment-2
- source: US4976522A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 5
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

| position | object distance | d3 | d10 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 12 | 1.083 | 2.223 | 3.09 | 49.4 |
| 2 | 14 | 0.464 | 2.843 | 4.1 | 33.95 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.88300 / 40.76 |  |
| 2 | 1.0452 | 1.6861 | air |  |
| 3 | infinity | d3 | air |  |
| 4 | 7.9567 | 0.65 | 1.51633 / 64.15 |  |
| 5 | -2.7652 | 0.1 | air |  |
| 6 | 26.632 | 0.7 | 1.51633 / 64.15 |  |
| 7 | -3.1752 | 0.1 | air |  |
| 8 | 4.9616 | 1.7 | 1.51633 / 64.15 |  |
| 9 | -1.5434 | 0.5 | 1.84666 / 23.78 |  |
| 10 | -4.1618 | d10 | air |  |
| 11 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 |
| f_2 | focal length | position 2 | 1.312 | mm | 0.004 | printed | Embodiment 2 |
| image_height_1 | image height | position 1, half field 49.4 degrees | 0.78 | mm | 0.0156 | printed | Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, as traced: the plane where the bundle of glass fibers or the
  image sensor begins.
- The patent prints one image height, 0.78, for both positions. The table gives 0.78 and 0.75 at the
  printed field angles. The focal lengths and the place of the image fit exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
