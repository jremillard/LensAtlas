# Laser scanning lens, 2 elements, 184 mm

- lens: US5179465A/embodiment-1
- source: US5179465A
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 184
- half_field_deg: 40
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 54.6 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 40 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 16.7 | 1.78569 |  |
| 2 | sphere | -181.29 | 12.1 | air |  |
| 3 | toroid | y: -575.78, x: -22.26 | 6.8 | 1.51920 | asphere |
| 4 | toroid | y: -247.28, x: -15.1 | 170.8 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.06691E-07 | 4.54821E-11 | -9.52776E-16 |
| 4 | 0 | -3.45955E-07 | 3.00766E-11 | 5.63771E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 184 | mm | 0.736 | printed | data of Embodiment 1, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 170.8 | mm | 0.683 | printed | data of Embodiment 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The second lens is plastic. The text calls it a toric lens with aspheric curves along the scan
  line; it does not say about which axis the curve turns.
- Check of the scan: at 13.33, 26.67 and 40 degrees the beam lands at 42.7, 85.7 and 128.6 mm; the
  focal length times the angle gives 42.8, 85.6 and 128.4 mm.
- Across the scan line the image of the turning mirror lies 184.2 mm behind the lens, with a
  magnification of -2.21. The drum is at 170.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
