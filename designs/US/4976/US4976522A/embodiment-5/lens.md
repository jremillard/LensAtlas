# Endoscope objective with two focal lengths, 2.265 and 3.748 mm, field 80.6 to 43.5 degrees

- lens: US4976522A/embodiment-5
- source: US4976522A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 9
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
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d9 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 16 | 3.154 | 0.7 | 5.5 | 40.3 |
| 2 | 12 | 0.5 | 3.354 | 9.93 | 21.75 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2823 | 0.8 | 1.88300 / 40.78 |  |
| 2 | -3.5704 | 0.4 | 1.53256 / 85.91 |  |
| 3 | 2.173 | 0.65 | air |  |
| 4 | infinity | 5.15 | 1.80610 / 40.95 |  |
| 5 | infinity | d5 | air |  |
| 6 | 6.0248 | 1.3 | 1.56873 / 63.16 |  |
| 7 | -8.1683 | 0.1 | air |  |
| 8 | infinity | 0.9 | 1.56873 / 63.16 |  |
| 9 | -6.6042 | d9 | air |  |
| 10 | 21.7526 | 1.8 | 1.53256 / 45.91 |  |
| 11 | -2.3886 | 0.7 | 1.84666 / 23.78 |  |
| 12 | -8.7018 | 0.15 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.15 |  |
| 14 | infinity | 3.4526 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.15 |  |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.265 | mm | 0.00906 | printed | Embodiment 5 |
| f_2 | focal length | position 2 | 3.748 | mm | 0.00906 | printed | Embodiment 5 |
| image_height_2 | image height | position 2, half field 21.75 degrees | 1.54 | mm | 0.0308 | printed | Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, as traced: the plane where the bundle of glass fibers or the
  image sensor begins.
- The patent prints one image height, 1.54, for both positions. The table gives 1.47 and 1.55 at the
  printed field angles. The focal lengths and the place of the image fit exactly.
- The Abbe number of the second glass is printed as 85.91, that of the glass with the same index
  further back as 45.91. One of the two is a misprint; it only changes the color error.
- The table was read by an AI from the text of the patent and traced before it was taken.
