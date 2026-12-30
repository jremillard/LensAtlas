# Laser scanning lens, 2 elements, 184 mm

- lens: US5179465A/embodiment-3
- source: US5179465A
- example: Embodiment 3, in text.md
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
- Stop: 60.1 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 40 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20.1 | 1.78569 |  |
| 2 | sphere | -160.7 | 35.1 | air |  |
| 3 | toroid | y: 3576.64, x: -18.96 | 7.8 | 1.48595 | asphere |
| 4 | toroid | y: -900.03, x: -14.11 | 146.6 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.48657E-08 | 3.10118E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 184 | mm | 0.736 | printed | data of Embodiment 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Aspheric term of surface 3: the patent prints B = -2.48657e-7. That would throw the focus more
  than 100 mm off at 30 degrees. With -2.48657e-8 the focus stays within 0.3 mm of the drum over the
  whole line and the height follows the focal length times the angle within 0.1 mm.
- The second lens is plastic. The text calls it a toric lens with aspheric curves along the scan
  line; it does not say about which axis the curve turns.
- Check of the scan: at 13.33, 26.67 and 40 degrees the beam lands at 42.7, 85.7 and 128.5 mm; the
  focal length times the angle gives 42.8, 85.6 and 128.5 mm.
- The drum stands 1.0 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.36: the
  image lies 150.5 mm behind the lens, the drum 146.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
