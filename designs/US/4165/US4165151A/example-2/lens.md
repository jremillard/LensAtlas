# Catadioptric telephoto lens with a small mirror, by Canon

- lens: US4165151A/example-2
- source: US4165151A
- example: Example 2, Table 4
- type: telephoto, mirrors and lenses
- elements: 7
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A compact mirror telephoto lens for cameras, by Canon, from the patent "Two-reflecting catadioptric
optical system". The light passes a positive lens and is reflected by the back of a lens, the
primary mirror. It passes a small meniscus lens before and after the reflection at the secondary
mirror and leaves through three cemented lenses in the middle of the primary mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 111.596 | 1.6 | 1.51633/64.1 |  |
| 2 | sphere | -395.3 | 18.595 | air |  |
| 3 | sphere | -39.272 | 1.6 | 1.51633/64.1 |  |
| 4 | sphere | -59.747 | -1.6 | mirror | primary mirror, back of the lens |
| 5 | sphere | -39.272 | -16.395 | air |  |
| 6 | sphere | 24.903 | -0.8 | 1.51633/64.1 |  |
| 7 | sphere | 20.602 | -0.4 | air |  |
| 8 | sphere | -39.052 | 0.4 | mirror | secondary mirror |
| 9 | sphere | 20.602 | 0.8 | 1.51633/64.1 |  |
| 10 | sphere | 24.903 | 15.595 | air |  |
| 11 | sphere | -10.218 | 0.8 | 1.51633/64.1 |  |
| 12 | sphere | -39.272 | 1.6 | 1.51633/64.1 |  |
| 13 | sphere | -59.747 | 0.8 | 1.8061/40.9 |  |
| 14 | sphere | -21.595 | 13.29662 | air |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints all thicknesses positive. Those between the primary and the secondary mirror have
  a minus sign here, because the light goes back.
- Misprint: the patent prints R_5 = 39.272 with the remark "(= R_3)", and R_3 is -39.272. So the
  minus sign is added.
- The size is for a focal length of 100. Condition (1) of the patent, the length from the first
  surface to the image divided by the focal length, is 0.359 for both examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
