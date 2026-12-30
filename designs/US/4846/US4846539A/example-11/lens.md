# Laser scanning lens, 2 elements, 100 mm

- lens: US4846539A/example-11
- source: US4846539A
- example: Example 11, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 27
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed, because 1.71221 is the glass SF10 at 780 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 27 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -86.394 | 4.084 | 1.60909 |  |
| 2 | toroid | y: infinity, x: 6.563 | 12.723 | air |  |
| 3 | toroid | y: infinity, x: -72.257 | 5.655 | 1.60909 |  |
| 4 | toroid | y: -40.452, x: -9.927 | 113.2362 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.4 | printed | data of Example 11, in text.md |
| f_x | focal length across the scan line (x) |  | 21.367 | mm | 0.0855 | printed | data of Example 11, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all its lenses to a focal length of 100 mm along the scan line.
- The text prints neither the distance from the turning mirror to the lens nor the picture distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
