# Tube lens of 164.6 mm for ultraviolet and visible light, with prism

- lens: US5103341A/table-v
- source: US5103341A
- example: Table V, FIG. 15, in text.md
- type: microscope tube lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 164.6
- wavelength_um: 0.58756
- reading: AI

## Description

The tube lens for the four ultraviolet microscope objectives of the same patent, by Carl Zeiss: a
pair of fused silica and fluorite with a thin air space between them, then the glass of the
binocular prism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.633.
- Field: image heights up to 12.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.46 | 5.7 | 1.4585 / 67.3 | fused silica, patent surface 121 |
| 2 | -42.17 | 1.13 | air | patent surface 122 |
| 3 | -40.388 | 3.8 | 1.4339 / 95.2 | fluorite, patent surface 123 |
| 4 | -281.84 | 9.001 | air | patent surface 124 |
| 5 | infinity | 42.04 | 1.4585 / 67.3 | fused silica, binocular prism, drawn straight, patent surface 125 |
| 6 | infinity | 119.3 | air | patent surface 126 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 164.6 | mm | 1 | printed | text, next to table V |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text speaks of a field of 25 mm.
- Aperture: the beam that the objectives of the patent send, from their focal length 164.6 / 100 and
  the numerical aperture 0.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
