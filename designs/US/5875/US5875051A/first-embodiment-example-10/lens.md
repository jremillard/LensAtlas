# Laser scanning lens, 1 element

- lens: US5875051A/first-embodiment-example-10
- source: US5875051A
- example: First embodiment, Example 10, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 41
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

- Object at infinity.
- Stop: 51.871 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 41 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 461.302, x: -73.845 | 21.754 | 1.53664 | asphere |
| 2 | toroid | y: -97.244, x: -20.63952 | 149.07 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 35.937 | -2.205E-07 | 2.732E-11 | -4.9587E-15 | 1.6248E-19 |

Radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 0.00082661 | 1.3218e-07 | 2.09082e-11 | -5.3157e-15 | -4.71e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_t | magnification across the scan line from the turning mirror to the drum, absolute value |  | 2.09 |  | 0.025 | printed | |β(0)| of the example, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror is parallel.
- Index: the patent prints 1.52664 here and 1.53664 in all other examples; US6141133A of the same
  family prints 1.53664 here too. It is taken.
- Surface 1: the patent prints K = -35.937 and D = 1.6048E-19 here. K = 35.937 and D = 1.6248E-19 of
  Example 1, the same lens, are taken: with them the focus stays on the drum, with the negative K it
  is 113 mm off at 41 degrees.
- Example 1 has nearly the same lens 2.9 mm closer to the mirror and with slightly converging light.
  It is left out: its focus across the scan line lies 21 mm behind the drum.
- Check: from 0 to 41 degrees the focus stays within 0.2 mm of the drum along the scan line and
  within 5.2 mm across it, with the changing radius.
- The patent does not print the half field for this example. 41 degrees gives about the printed
  scanning width.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.09: the
  image lies 149.1 mm behind the lens, the drum 149.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
