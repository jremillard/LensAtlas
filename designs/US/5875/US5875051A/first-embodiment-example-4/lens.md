# Laser scanning lens, 1 element

- lens: US5875051A/first-embodiment-example-4
- source: US5875051A
- example: First embodiment, Example 4, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 34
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

- Object at a distance of -723.161 from surface 1.
- Stop: 51.669 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 34 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 148.864 | 10.39 | 1.53664 | asphere |
| 2 | toroid | y: -562.372, x: -26.331 | 162.88 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.4534 | -7.09267E-07 | -2.21975E-10 | 6.07139E-14 | -8.33979E-18 |
| 2 | -462.3035 | -4.60398E-07 | -2.8972E-11 | -5.93656E-14 | 1.75926E-17 |

Radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | -0.0052874 | 1.9092e-06 | -3.4661e-10 | 8.6372e-13 | -3.6498e-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 34 deg | 108 | mm | 1.08 | printed | half of the scanning width W, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror runs together towards a point 774.830 mm behind the mirror (S in
  the patent), so the object distance is negative.
- Second embodiment, Example 6 is the same lens. It prints fm = 225.7 mm and an index of 1.5241; the
  lens with the index here has 220.46 mm.
- Check: from 0 to 34 degrees the focus stays within 0.9 mm of the drum along the scan line and
  within 0.4 mm across it, with the changing radius.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.85: the
  image lies 162.7 mm behind the lens, the drum 162.9 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
