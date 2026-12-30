# Laser scanning lens, 2 elements, 178.778 mm

- lens: US5646767A/embodiment-1
- source: US5646767A
- example: First embodiment, Table 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 178.778
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of two lenses. Toric surfaces
give it a different power across the scan line: there it images the mirror facet onto the drum, so
that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 18.64 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -149.38 | 20 | 1.6091 |  |
| 2 | toroid | y: infinity, x: 52.8 | 9.35 | air |  |
| 3 | sphere | infinity | 16 | 1.7123 |  |
| 4 | toroid | y: -83, x: -26.6 | 201.33 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 178.778 | mm | 0.715 | printed | data of First embodiment, Table 1, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 201.33 | mm | 0.805 | printed | data of First embodiment, Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Embodiments 2 and 3 use the same lens. They differ in small shifts and tilts that straighten the
  scan line, which is slightly bent because the beam meets the mirror at an angle.
- Across the scan line the image of the turning mirror lies 435.7 mm behind the lens, with a
  magnification of -7.38. The drum is at 201.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
