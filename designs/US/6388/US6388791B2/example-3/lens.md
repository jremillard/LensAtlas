# Laser scanning lens, 3 elements

- lens: US6388791B2/example-3
- source: US6388791B2
- example: Third example, Tables 3 and 4 (surfaces 8 to 14), in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Hitachi, made of three lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- The wavelength of the index is not printed.

## System

- Object at infinity.
- Stop: 10.3 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 11 | 1.498 |  |
| 2 | sphere | 210 | 28.1 | air |  |
| 3 | sphere | 977 | 20 | 1.498 |  |
| 4 | toroid | y: -79, x: -28.8 | 180.9 | air |  |
| 5 | toroid | y: infinity, x: 32.8 | 7 | 1.498 |  |
| 6 | toroid | y: infinity, x: -32.8 | 31 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tilt | paraxial image of the turning mirror across the scan line (x), distance from the last surface: it lies on the drum |  | 31 | mm | 0.3 | printed | Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Surfaces 5 and 6 are the long lens near the drum with cylinder faces.
- Table 4 gives a surface 12 of the patent (surface 4 here) more terms: a09 X Y² with -4.4E-06, a13
  X² Y² with 4.9E-06, a15 Y⁴ with 8.5E-06, a24 X⁴ Y² with 2.6E-06, a26 X² Y⁴ with 8.0E-06, where X
  is along the scan line. They are left out: taken in mm, as printed, they would be far too strong,
  so the powers of ten or the units are not those of the text. Without them the lens is sharp over
  the scan.
- The cylinder lens in front of the turning mirror has the radius 25.1 mm, 3 mm of glass with the
  index 1.52, and stands 47 mm from the mirror.
- The drum stands 0.5 mm behind the paraxial focus along the scan line. That evens out the field
  curvature over the scan.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.607:
  the image lies 31.1 mm behind the lens, the drum 31.0 mm.
- Check over the whole scan up to 30 degrees on both sides: along the scan line the focus stays
  within 0.6 mm of the drum. Across it the focus lies between -1.8 and +0.1 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 0.51 and 0.61.
- The table was read by an AI from the text of the patent and traced before it was taken.
