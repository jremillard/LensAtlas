# Laser scanning lens, 1 element

- lens: US5875051A/first-embodiment-example-3
- source: US5875051A
- example: First embodiment, Example 3, in text.md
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

- Object at a distance of 410.071 from surface 1.
- Stop: 22.381 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 108.503 | 10 | 1.53664 | asphere |
| 2 | toroid | y: -121.259, x: -13.915 | 142.519 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -56.32541 | -3.4661E-06 | 1.98195E-09 | -1.32194E-13 | 5.00528E-17 |
| 2 | 4.91312 | -3.24924E-06 | 1.44308E-09 | -1.89357E-12 | 1.43613E-15 |

Radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | -0.0066641 | 1.0956e-05 | -6.2958e-09 | 3.4232e-12 | -3.6141e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 45 deg | 108 | mm | 1.08 | printed | half of the scanning width W, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror runs slightly apart: it comes from a point 387.69 mm in front of
  the mirror (S = -387.690 in the patent).
- Second embodiment, Example 2 is the same lens. It prints fm = 108.193; the lens has 108.35 mm.
- Check: from 0 to 45 degrees the focus stays within 0.8 mm of the drum along the scan line and
  within 1.0 mm across it, with the changing radius.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -5.08: the
  image lies 143.0 mm behind the lens, the drum 142.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
