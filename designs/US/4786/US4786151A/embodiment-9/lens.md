# Laser scanning lens, 3 elements, 280 mm, f/30

- lens: US4786151A/embodiment-9
- source: US4786151A
- example: Embodiment 9, in text.md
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
- Stop: 22 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 1280.344 | 5 | 1.51117 |  |
| 2 | sphere | 193.891 | 20.37 | air |  |
| 3 | toroid | y: -55.8, x: infinity | 11.6 | 1.51117 |  |
| 4 | toroid | y: -67.4, x: -31.599 | 0.596 | air |  |
| 5 | sphere | 859.343 | 15 | 1.51117 |  |
| 6 | sphere | -97.53 | 325.2589 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 280 | mm | 1.12 | printed | data of Embodiment 9, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 325.258 | mm | 1.3 | printed | data of Embodiment 9, in text.md |
| f_x | focal length across the scan line (x) |  | 49.3 | mm | 0.197 | printed | data of Embodiment 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the patent prints a magnification of -5.69. It is the one for a picture
  exactly on the drum; the line focus then stands 0.8 mm in front of the mirror.
- Check of the scan: at 10.67, 21.33 and 32 degrees the beam lands at 52.2, 104.5 and 156.6 mm; the
  focal length times the angle gives 52.1, 104.2 and 156.4 mm.
- Across the scan line the image of the turning mirror lies 353.9 mm behind the lens, with a
  magnification of -6.27. The drum is at 325.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
