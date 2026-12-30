# Laser scanning lens, 3 elements, 188 mm, f/30

- lens: US4786151A/embodiment-2
- source: US4786151A
- example: Embodiment 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 188
- f_number: 30
- half_field_deg: 32.5
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Minolta, made of three lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: 20 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -382.56 | 5 | 1.51117 |  |
| 2 | sphere | 643.575 | 21 | air |  |
| 3 | toroid | y: -54.2, x: infinity | 5 | 1.51117 |  |
| 4 | toroid | y: -59.2, x: -27.371 | 0.2 | air |  |
| 5 | sphere | -2257.387 | 13 | 1.78571 |  |
| 6 | sphere | -104.904 | 208.9498 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 188 | mm | 0.752 | printed | data of Embodiment 2, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 208.951 | mm | 0.836 | printed | data of Embodiment 2, in text.md |
| f_x | focal length across the scan line (x) |  | 41.4 | mm | 0.166 | printed | data of Embodiment 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the patent prints a magnification of -4.12, for a line focus about 0.9 mm in
  front of the mirror.
- Picture distance: the patent prints s' = 209.951. 208.951 is taken: the lens has 208.95 mm, and
  only this distance gives the printed magnification.
- Check of the scan: at 10.83, 21.67 and 32.5 degrees the beam lands at 35.6, 71.3 and 106.8 mm; the
  focal length times the angle gives 35.5, 71.1 and 106.6 mm.
- Across the scan line the image of the turning mirror lies 223.7 mm behind the lens, with a
  magnification of -4.48. The drum is at 208.9 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
