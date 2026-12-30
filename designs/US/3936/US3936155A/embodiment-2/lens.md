# Projection lens, 3 elements, 100 mm

- lens: US3936155A/embodiment-2
- source: US3936155A
- example: Embodiment 2 (figure 2) in text.md
- type: projection lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Heinrich Reichmann from the patent "Three-element projection lenses". It has 3
elements with spherical surfaces only. The focal length is 100 mm, with a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.344 | 3.95 | 1.52249 / 59.48 | element 1 |
| 2 | -82.598 | 1.27 | air |  |
| 3 | -43.484 | 0.51 | 1.52249 / 59.48 | element 2 |
| 4 | 16.18 | 11.04 | air |  |
| 5 | 137.117 | 2.36 | 1.52249 / 59.48 | element 3 |
| 6 | -62.876 | 86.06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 (figure 2) in text.md |
| bf | paraxial focus from the last surface |  | 86.06 | mm | 0.1 | printed | Embodiment 2 (figure 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the intercept length 86.06; the table gives 86.02.
- The patent prints lens diameters of 16.5, 16.5 and 20.6, but no F-number.
- All three lenses are of ordinary spectacle glass: the patent is about a cheap lens for overhead
  projectors.
- The table was read by an AI from the text of the patent and traced before it was taken.
