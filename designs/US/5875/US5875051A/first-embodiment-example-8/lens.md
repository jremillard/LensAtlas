# Laser scanning lens, 1 element

- lens: US5875051A/first-embodiment-example-8
- source: US5875051A
- example: First embodiment, Example 8, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of one lens. Toric surfaces give it a different
power across the scan line: there it images the mirror facet onto the drum, so that a tilted facet
does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it (special toric surface): r(Y) = r + D2 Y² + D4 Y⁴
  + D6 Y⁶ + D8 Y⁸ + D10 Y¹⁰ + D12 Y¹², with Y along the scan line. The patent calls the coefficients
  b to g. The radius cell has r, the value on the axis (a in the patent).

## System

- Object at a distance of -268.082 from surface 1.
- Stop: 48.618 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 200.224, x: -30 | 20 | 1.53664 | asphere |
| 2 | toroid | y: -224.092, x: -15.32 | 106.282 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -30.5827 | -1.5926E-07 | -4.0453E-12 | 6.0017E-15 | -3.9857E-19 |
| 2 | 1.19901 | -3.2013E-07 | 7.0624E-12 | -9.2418E-15 | 1.9593E-18 |

Radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 | D12 |
|---|---|---|---|---|---|---|
| 1 | 0.01521146 | -6.399798e-05 | 1.166608e-07 | -9.651438e-11 | 3.652588e-14 | -5.073881e-18 |
| 2 | 0.00112584 | -3.490667e-06 | 5.91427e-09 | -4.057836e-12 | 1.284796e-15 | -1.500234e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 45 deg | 108 | mm | 1.08 | printed | half of the scanning width W, in text.md |
| magnification_t | magnification across the scan line from the turning mirror to the drum, absolute value |  | 1.46 |  | 0.018 | printed | |β(0)| of the example, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror runs together towards a point 316.7 mm behind the mirror (S in the
  patent), so the object distance is negative.
- Coefficient a of surface 1: the patent prints 30 here, and -30.0 in its table of the same surface.
- Surface 1: B, C and D are those of Example 13, the same lens (-4.0453E-12, 6.0017E-15,
  -3.9857E-19). Here the patent repeats B and C of Example 7, and the focus would be 33 mm off at 45
  degrees.
- Check: from 0 to 45 degrees the focus stays within 0.2 mm of the drum along the scan line and
  within 1.0 mm across it, with the changing radius.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.46: the
  image lies 106.4 mm behind the lens, the drum 106.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
