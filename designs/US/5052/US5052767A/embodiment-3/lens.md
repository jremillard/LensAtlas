# Lenses that make a flat laser line on a turning mirror, 633 nm

- lens: US5052767A/embodiment-3
- source: US5052767A
- example: Embodiment 3, Table 3, in text.md
- type: laser beam shaper
- elements: 4
- surfaces: sphere, toroid or cylinder
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.633
- reading: AI

## Description

A cylinder lens and a cemented lens in front of the turning mirror of a laser recorder, by Dainippon
Screen. Along the scan line they widen the beam and keep it parallel. Across it they focus the beam
to a line on the mirror, so that a tilted mirror facet does no harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane.
- Refractive indices are those at 633 nm, as printed.
- Here y is the direction across the scan line, in which the beam is focused on the turning mirror,
  and x the direction along the scan line.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: not given. Use 1. No expected value depends on it.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: 30.2 | 3 | 1.83957 |  |
| 2 | toroid | y: infinity, x: -9.66 | 1 | 1.77748 |  |
| 3 | sphere | infinity | 85 | air |  |
| 4 | sphere | 119.92 | 3 | 1.51509 |  |
| 5 | sphere | -13.28 | 1 | 1.61656 |  |
| 6 | sphere | -30.62 | 59.4 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image across the scan line (y), from the last surface |  | 59.4 | mm | 0.05 | printed | Table 3, text.md |
| f3 | focal length of the cemented lens |  | 59.78 | mm | 0.239 | printed | Table 3, text.md |
| f2 | focal length of the cylinder lens along the scan line (x) |  | 29.47 | mm | 0.118 | printed | Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image plane is the turning mirror. Along the scan line the beam leaves parallel and is 2.03
  times as wide as before.
- The table was read by an AI from the text of the patent and traced before it was taken.
