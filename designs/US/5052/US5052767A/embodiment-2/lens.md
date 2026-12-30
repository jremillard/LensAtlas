# Lenses that make a flat laser line on a turning mirror, 633 nm

- lens: US5052767A/embodiment-2
- source: US5052767A
- example: Embodiment 2, Table 2, in text.md
- type: laser beam shaper
- elements: 3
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
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: -10 | 3 | 1.51509 |  |
| 2 | sphere | infinity | 23.8 | air |  |
| 3 | sphere | -53.75 | 3 | 1.77748 |  |
| 4 | sphere | -10.58 | 0.5 | 1.83957 |  |
| 5 | sphere | -21.05 | 50 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image across the scan line (y), from the last surface |  | 50 | mm | 0.05 | printed | Table 2, text.md |
| f3 | focal length of the cemented lens |  | 48.53 | mm | 0.194 | printed | Table 2, text.md |
| f2 | focal length of the cylinder lens along the scan line (x) |  | -19.41 | mm | 0.0776 | printed | Table 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image plane is the turning mirror. Along the scan line the beam leaves parallel and is 2.50
  times as wide as before.
- Radius 1 is printed 10.0 without a sign. The printed focal length of -19.41 mm shows that it is
  negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
