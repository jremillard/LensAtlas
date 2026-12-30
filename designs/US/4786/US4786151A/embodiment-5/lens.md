# Laser scanning lens, 3 elements, 280 mm, f/30

- lens: US4786151A/embodiment-5
- source: US4786151A
- example: Embodiment 5, in text.md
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
| 1 | sphere | 774.096 | 5 | 1.51117 |  |
| 2 | sphere | 252.655 | 38.001 | air |  |
| 3 | toroid | y: -69, x: infinity | 10 | 1.51117 |  |
| 4 | toroid | y: -79, x: -40.626 | 0.871 | air |  |
| 5 | sphere | infinity | 15 | 1.58871 |  |
| 6 | sphere | -120.493 | 316.5701 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 280 | mm | 1.12 | printed | data of Embodiment 5, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 316.326 | mm | 1.27 | printed | data of Embodiment 5, in text.md |
| f_x | focal length across the scan line (x) |  | 60.5 | mm | 0.242 | printed | data of Embodiment 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the patent prints a magnification of -4.29, for a line focus about 0.9 mm in
  front of the mirror.
- Index of element 3: the patent prints 1.58571. With 1.58871 the focal length (280 mm), the picture
  distance (316.3 mm) and the focal length across the scan (60.5 mm) all come out within 0.1%; with
  the printed number they miss by up to 0.9%. A single wrong digit is likely, but the page itself
  was not checked.
- Check of the scan: at 10.67, 21.33 and 32 degrees the beam lands at 52.2, 104.6 and 156.8 mm; the
  focal length times the angle gives 52.2, 104.3 and 156.5 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -4.56: the
  image lies 332.2 mm behind the lens, the drum 316.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
