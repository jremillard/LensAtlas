# Laser scanning lens, 3 elements, 280 mm, f/30

- lens: US4786151A/embodiment-8
- source: US4786151A
- example: Embodiment 8, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 280
- f_number: 30
- half_field_deg: 32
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
- Stop: 30 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -225.733 | 3.2 | 1.51117 |  |
| 2 | sphere | 590.873 | 16.9 | air |  |
| 3 | toroid | y: -63.35, x: infinity | 8 | 1.78571 |  |
| 4 | toroid | y: -71.35, x: -48.924 | 2.4 | air |  |
| 5 | sphere | infinity | 12 | 1.78571 |  |
| 6 | sphere | -124.153 | 326.2654 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 280 | mm | 1.12 | printed | data of Embodiment 8, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 326.27 | mm | 1.31 | printed | data of Embodiment 8, in text.md |
| f_x | focal length across the scan line (x) |  | 49.9 | mm | 0.2 | printed | data of Embodiment 8, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the patent prints a magnification of -5.6. It is the one for a picture
  exactly on the drum; the line focus then stands 0.8 mm in front of the mirror.
- Check of the scan: at 10.67, 21.33 and 32 degrees the beam lands at 52.2, 104.6 and 156.9 mm; the
  focal length times the angle gives 52.1, 104.2 and 156.4 mm.
- Across the scan line the image of the turning mirror lies 353.8 mm behind the lens, with a
  magnification of -6.15. The drum is at 326.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
