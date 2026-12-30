# Endoscope objective with two focal lengths, 1 and 1.312 mm, field 85.5 to 60.5 degrees

- lens: US4976522A/embodiment-7
- source: US4976522A
- example: Embodiment 7, in text.md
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

| position | object distance | d3 | d10 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 12 | 1.026 | 2.205 | 3.07 | 42.75 |
| 2 | 14 | 0.406 | 2.825 | 4.08 | 30.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.0456 | 0.5 | 1.51633 / 64.15 | asphere |
| 2 | 0.8074 | 1.6567 | air |  |
| 3 | infinity | d3 | air |  |
| 4 | 6.9407 | 0.65 | 1.51633 / 64.15 |  |
| 5 | -4.0459 | 0.1 | air |  |
| 6 | 5.7317 | 0.7 | 1.51633 / 64.15 |  |
| 7 | -3.461 | 0.1 | air |  |
| 8 | 5.3424 | 1.7 | 1.51633 / 64.15 |  |
| 9 | -1.5 | 0.5 | 1.84666 / 23.78 |  |
| 10 | -3.8961 | d10 | air |  |
| 11 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | 0 | 1.9829E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 7 |
| f_2 | focal length | position 2 | 1.312 | mm | 0.004 | printed | Embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, as traced: the plane where the bundle of glass fibers or the
  image sensor begins.
- The patent prints one image height, 0.71, for both positions. The table gives 0.64 and 0.65 at the
  printed field angles. The focal lengths and the place of the image fit exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
