# Endoscope objective with two focal lengths, 1 and 2.172 mm, field 98.1 to 41.1 degrees

- lens: US4976522A/embodiment-3
- source: US4976522A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 5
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
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d10 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 9 | 2.931 | 2.291 | 4.03 | 49.05 |
| 2 | 22 | 0.966 | 4.256 | 4.94 | 20.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.88300 / 40.76 |  |
| 2 | 1.34 | d2 | air |  |
| 3 | infinity | 0.6529 | air |  |
| 4 | 3.4756 | 0.6 | 1.51633 / 64.15 | asphere |
| 5 | -3.7048 | 0.1 | air |  |
| 6 | -14.6253 | 0.6 | 1.51633 / 64.15 |  |
| 7 | -2.526 | 0.1 | air |  |
| 8 | 23.2463 | 1.5 | 1.51633 / 64.15 |  |
| 9 | -1.2923 | 0.5 | 1.84666 / 23.78 |  |
| 10 | -2.908 | d10 | air |  |
| 11 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | -2.599E-02 | 3.444E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 3 |
| f_2 | focal length | position 2 | 2.172 | mm | 0.004 | printed | Embodiment 3 |
| image_height_1 | image height | position 1, half field 49.05 degrees | 0.78 | mm | 0.0156 | printed | Embodiment 3 |
| image_height_2 | image height | position 2, half field 20.55 degrees | 0.78 | mm | 0.0156 | printed | Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, as traced: the plane where the bundle of glass fibers or the
  image sensor begins.
- The table was read by an AI from the text of the patent and traced before it was taken.
