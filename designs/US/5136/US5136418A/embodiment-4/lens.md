# Laser scanning lens, 2 elements, 100 mm

- lens: US5136418A/embodiment-4
- source: US5136418A
- example: Embodiment 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 31.85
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
- Stop: 3.607 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 31.85 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: -12.025 | 6.012 | 1.71221 |  |
| 2 | toroid | y: 180.374, x: 12.025 | 19.48 | air |  |
| 3 | toroid | y: infinity, x: -48.701 | 9.62 | 1.675 |  |
| 4 | toroid | y: -53.212, x: -13.239 | 109.9599 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.4 | printed | data of Embodiment 4, in text.md |
| f_x | focal length across the scan line (x) |  | 16.08 | mm | 0.0643 | printed | data of Embodiment 4, in text.md |
| magnification_t | magnification across the scan line from the turning mirror to the drum, absolute value |  | 2.067 |  | 0.15 | printed | data of Embodiment 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent scales all its lenses to a focal length of 100 mm along the scan line.
- Check of the scan: at 10.62, 21.23 and 31.85 degrees the beam lands at 18.5, 37.0 and 55.3 mm; the
  focal length times the angle gives 18.5, 37.1 and 55.6 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.07: the
  image lies 110.5 mm behind the lens, the drum 110.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
