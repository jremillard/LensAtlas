# Laser scanning lens, 1 element

- lens: US5875051A/first-embodiment-example-7
- source: US5875051A
- example: First embodiment, Example 7, in text.md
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

- Object at a distance of -515.684 from surface 1.
- Stop: 38.916 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 168.191, x: -31 | 15 | 1.53664 | asphere |
| 2 | toroid | y: -188.994, x: -13.91 | 120.984 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -39.924 | -3.4224E-07 | 2.2792E-13 | 8.0209E-15 | -8.7059E-19 |
| 2 | 4.83792 | -4.9817E-07 | 7.7236E-12 | -1.6386E-14 | 1.7827E-18 |

Radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 | D12 |
|---|---|---|---|---|---|---|
| 1 | -0.0326507 | -0.000290654 | 5.99426e-07 | -3.979759e-10 | 4.109081e-14 | 2.443981e-17 |
| 2 | -0.002866184 | -1.21239e-05 | 2.690094e-08 | -2.090761e-11 | 6.668513e-15 | -6.734702e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 45 deg | 108 | mm | 1.08 | printed | half of the scanning width W, in text.md |
| magnification_t | magnification across the scan line from the turning mirror to the drum, absolute value |  | 2.19 |  | 0.026 | printed | |β(0)| of the example, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror runs together towards a point 554.6 mm behind the mirror (S in the
  patent), so the object distance is negative.
- Surface 2: the patent prints K = -4.83792 here and 4.83792 in the second embodiment, Example 4,
  the same lens. Only the positive one keeps the focus on the drum (30 mm off at 45 degrees with the
  other).
- Surface 1: B and C are those of Example 12, the same lens (2.2792E-13 and 8.0209E-15). Here the
  patent prints 2.2729E-13 and 8.0109E-15. The difference has no effect.
- Check: from 0 to 45 degrees the focus stays within 0.4 mm of the drum along the scan line and
  within 0.6 mm across it, with the changing radius.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.18: the
  image lies 120.6 mm behind the lens, the drum 121.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
