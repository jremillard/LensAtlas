# Laser scanning lens, 2 elements, 100 mm

- lens: US5136418A/embodiment-7
- source: US5136418A
- example: Embodiment 7, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 31.7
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
- Stop: 12.025 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 31.7 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: -60.125 | 6.012 | 1.74405 |  |
| 2 | toroid | y: 195.345, x: 2.405 | 16.691 | air |  |
| 3 | toroid | y: infinity, x: -129.869 | 9.62 | 1.70217 |  |
| 4 | toroid | y: -55.176, x: -13.394 | 108.509 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.4 | printed | data of Embodiment 7, in text.md |
| f_x | focal length across the scan line (x) |  | 11.524 | mm | 0.0461 | printed | data of Embodiment 7, in text.md |
| magnification_t | magnification across the scan line from the turning mirror to the drum, absolute value |  | 0.698 |  | 0.15 | printed | data of Embodiment 7, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent scales all its lenses to a focal length of 100 mm along the scan line.
- Check of the scan: at 10.57, 21.13 and 31.7 degrees the beam lands at 18.5, 36.9 and 55.3 mm; the
  focal length times the angle gives 18.4, 36.9 and 55.3 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.697:
  the image lies 108.6 mm behind the lens, the drum 108.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
