# Laser scanning lens, 3 elements, 429.37 mm, f/30.67

- lens: US5657146A/embodiment
- source: US5657146A
- example: Table I, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 429.37
- f_number: 30.67
- half_field_deg: 22
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Samsung, made of three lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -112.9178, x: -15 | 17 | 1.484 |  |
| 2 | toroid | y: 267.7744, x: 14.37 | 7 | air |  |
| 3 | toroid | y: 373.5867, x: 196.3 | 20 | 1.484 |  |
| 4 | toroid | y: -164.6434, x: -42.51 | 5 | air |  |
| 5 | toroid | y: infinity, x: 57.2204 | 20 | 1.484 |  |
| 6 | toroid | y: -154.7648, x: -60.19 | 507.4735 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 429.37 | mm | 1.72 | printed | data of Table I, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances from the turning mirror to the lens and from the lens to the drum are not printed.
  The last thickness is the calculated focus along the scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.
