# Endoscope objective with two focal lengths, 2.265 and 3.679 mm, field 83.5 to 45.8 degrees

- lens: US4976522A/embodiment-6
- source: US4976522A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d8 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 16 | 3.104 | 0.7 | 5.4 | 41.75 |
| 2 | 12 | 0.5 | 3.304 | 9.64 | 22.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.9594 | 0.6 | 1.53256 / 45.91 | asphere |
| 2 | 2.3414 | 0.65 | air |  |
| 3 | infinity | 5.15 | 1.80610 / 40.95 |  |
| 4 | infinity | d4 | air |  |
| 5 | 6.5824 | 1.3 | 1.56873 / 63.16 |  |
| 6 | -7.9659 | 0.1 | air |  |
| 7 | 163.6489 | 0.9 | 1.56873 / 63.16 |  |
| 8 | -6.4264 | d8 | air |  |
| 9 | 9.4536 | 1.8 | 1.51742 / 52.41 |  |
| 10 | -2.5762 | 0.7 | 1.84666 / 23.78 |  |
| 11 | -12.9018 | 0.15 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.15 |  |
| 13 | infinity | 2.8897 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.15 |  |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | 0 | 3.8731E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.265 | mm | 0.00906 | printed | Embodiment 6 |
| f_2 | focal length | position 2 | 3.679 | mm | 0.00906 | printed | Embodiment 6 |
| image_height_1 | image height | position 1, half field 41.75 degrees | 1.58 | mm | 0.0316 | printed | Embodiment 6 |
| image_height_2 | image height | position 2, half field 22.9 degrees | 1.58 | mm | 0.0316 | printed | Embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, as traced: the plane where the bundle of glass fibers or the
  image sensor begins.
- The table was read by an AI from the text of the patent and traced before it was taken.
