# Laser scanning lens, 3 elements, 100 mm

- lens: US5136412A/embodiment-3
- source: US5136412A
- example: Embodiment 3, Table 4, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 37
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of three lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive indices are as printed, taken to be those at 780 nm.

## System

- Object at infinity.
- Stop: 15.62 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 37 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -62.45 | 4.31 | 1.51 |  |
| 2 | sphere | 192.01 | 0.11 | air |  |
| 3 | sphere | 192.01 | 9.16 | 1.62 |  |
| 4 | sphere | -51.56 | 15.19 | air |  |
| 5 | toroid | y: infinity, x: -33.86 | 14.08 | 1.62 |  |
| 6 | toroid | y: -120.89, x: -15.51 | 94.44 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.9 | printed | data of Embodiment 3, Table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The indices are printed with two decimals only, so the focal length is not exact. The image
  distance is the printed one.
- Check of the scan: at 12.33, 24.67 and 37 degrees the beam lands at 21.5, 43.0 and 64.3 mm; the
  focal length times the angle gives 21.3, 42.7 and 64.0 mm.
- The drum stands 1.1 mm behind the paraxial focus along the scan line. That evens out the field
  curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
