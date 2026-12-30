# Laser scanning lens, 3 elements, 170.4 mm

- lens: US5136412A/prior-art
- source: US5136412A
- example: Table 1, prior art, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 170.4
- half_field_deg: 37.5
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of three lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive indices are as printed, taken to be those at 780 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: not given. Use 4.26. No expected value depends on it.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -31.905 | 4.7 | 1.51072 |  |
| 2 | sphere | -156.19 | 2.095 | air |  |
| 3 | sphere | -107.66 | 16.7 | 1.76591 |  |
| 4 | sphere | -52.701 | 1 | air |  |
| 5 | toroid | y: infinity, x: -157.46 | 16.1 | 1.78569 |  |
| 6 | toroid | y: -131.56, x: -38.208 | 219.114 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 170.4 | mm | 0.682 | printed | data of Table 1, prior art, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A lens that the patent describes as known before, from US4674825A. The distance of the turning
  mirror is not printed. With the mirror 35 to 40 mm in front of the lens the field along the scan
  line is flat within 0.6 mm, and its image across the scan line falls near the drum.
- The patent prints "FNO = 4". At f/4 the light on the axis misses by 29 wavelengths, so 40 is
  probably meant. The pupil here is that of f/40.
- The table was read by an AI from the text of the patent and traced before it was taken.
