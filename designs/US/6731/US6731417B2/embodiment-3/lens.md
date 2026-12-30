# Laser scanning lens, 4 elements, 329.55 mm

- lens: US6731417B2/embodiment-3
- source: US6731417B2
- example: Third embodiment, Table 3, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 329.55
- half_field_deg: 27.3
- wavelength_um: 0.78
- reading: AI

## Description

A long f-theta lens, by Pentax, for a printer or film exposer that writes with two laser beams of
different color (730 and 780 nm) at once. Toric surfaces give it a different power across the scan
line: there it images the mirror facet onto the drum, so that a tilted facet does no harm. The table
runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm, one of the two wavelengths.
- Index at 730 nm: 1.63779, 1.58382, 1.58382, 1.76935.

## System

- Object at infinity.
- Stop: 85.96 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 27.3 degrees.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -661.4 | 12 | 1.63552 |  |
| 2 | toroid | y: infinity, x: 99.32 | 12.63 | air |  |
| 3 | sphere | 816.5 | 33.7 | 1.58252 |  |
| 4 | toroid | y: -203.05, x: -44.3 | 22.4 | air |  |
| 5 | sphere | -912 | 31.3 | 1.58252 |  |
| 6 | sphere | -180.406 | 12 | air |  |
| 7 | sphere | -166.058 | 10 | 1.76591 |  |
| 8 | sphere | -337.5 | 281.85 | air |  |
| 9 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 329.55 | mm | 1.32 | printed | data of Third embodiment, Table 3, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 281.85 | mm | 1.13 | printed | data of Third embodiment, Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the focus lies 17 to 27 mm behind the drum if the light has its line focus
  exactly on the mirror. The patent does not print where that focus is.
- The scan width is 314 mm. The angle is half of it divided by the focal length.
- Check from 0 to 27.3 degrees: along the scan line the focus stays within 0.0 mm of the drum.
- Across the scan line the image of the turning mirror lies 308.8 mm behind the lens, with a
  magnification of -2.44. The drum is at 281.9 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
