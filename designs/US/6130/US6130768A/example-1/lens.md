# Laser scanning lens, 2 elements, long lens of changing radius

- lens: US6130768A/example-1
- source: US6130768A
- example: First example, second group data, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 42
- wavelength_um: 0.67
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh. A thick lens with two aspheres focuses the beam along
the scan line. A long lens nearer to the drum images the facet of the turning mirror onto the drum;
its radius across the scan line changes along its length.  The table runs from the turning mirror to
the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r_x(y) = r_x + D2 y² + D4 y⁴ + ... + D12 y¹².
  The patent prints this as a formula for the curvature, but the size of the numbers only fits the
  radius.

## System

- Object at infinity.
- Stop: 52.71 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 42 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -312.6 | 31.4 | 1.527 | element 1, asphere |
| 2 | even asphere | -82.95 | 78 | air | asphere |
| 3 | toroid | y: -500, x: -47.85 | 3.5 | 1.527 | element 2, asphere |
| 4 | toroid | y: -700, x: -23.38 | 137.46 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.667 | 1.79E-07 | 1.08E-12 | -3.18E-14 | 3.74E-18 |
| 2 | 0.02 | 2.5E-07 | 9.61E-12 | 4.54E-15 | -3.03E-18 |
| 3 | -71.73 | 4.33E-08 | -5.97E-13 | -1.28E-16 | 5.73E-21 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 | D12 |
|---|---|---|---|---|---|---|
| 3 | 0.00159 | -2.32e-07 | 6.6e-11 | -5.61e-16 | 2.18e-20 | -1.25e-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| df | distance between the focus across and along the scan line | beam at 0 deg, light from a line on the turning mirror across the scan | 0 | mm | 2 | printed | text: the curvature of field in both directions is about 1 mm or less |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The distance from the last surface to the drum is not printed. 137.46 mm is where parallel light
  comes together along the scan line.
- Check with real rays: the beam lands at 55.8, 111.5, 148.2 mm for 15, 30 and 40 degrees and its
  focus along the scan line stays within 3.5 mm.
- The patent turns the two lenses by -0.04 and +0.26 degrees in the plane of the scan, to balance
  the turning mirror, whose facet moves while it turns. The table here has the lenses in one line.
- The numbers of the changing radius (b2 to b12) are kept as printed, but they cannot all be right:
  with them the focus across the scan line is 5 mm off at 15 degrees and 53 mm at 30 degrees, though
  the patent says 1 mm. With 6.60E-12 for b6 and -5.61E-17 for b8 it would stay within a few mm. Two
  powers of ten at once are not proven, so nothing was changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
