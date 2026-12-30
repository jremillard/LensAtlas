# Laser scanning lens, 1 element, two different halves

- lens: US6075638A/embodiment-2
- source: US6075638A
- example: Second embodiment, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 45.2
- wavelength_um: 0.78
- reading: AI

## Description

A single plastic lens for a laser printer, by Ricoh. The two halves are shaped a little differently,
to make good for the wandering reflecting point of the turning polygon. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The two halves of the lens have different aspheric terms. A4 and so on are for the side + of the
  patent, A4e and so on for the side - of the patent. On that side K is -41.86 for surface 1, 2.335
  for surface 2.
- The radius of the last surface across the scan line changes along it: Rs(Y) = Rs + D2 Y² + D4 Y⁴ +
  D6 Y⁶ + D8 Y⁸ + D10 Y¹⁰, with Y along the scan line. Rs is the value in the radius cell. The
  radius is measured in the plane parallel to the axis. D2s and so on are for the side + of the
  patent, D2e and so on for the side - of the patent.
- Surface 1 is made by turning its curve along the scan line about an axis parallel to the scan
  line, 40 mm in front of the vertex. So its radius across the scan line changes a little along it.

## System

- Object at a distance of -277.6 from surface 1.
- Stop: 48 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.2 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 200, x: -40 | 20 | 1.53 | asphere |
| 2 | toroid | y: -210, x: -16.106 | 107 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -37.062 | -2.217E-07 | 2.467E-11 | 2.178E-15 | -3.083E-19 |
| 2 | 3.266 | -4.045E-07 | 2.629E-11 | -6.465E-15 | 1.431E-18 |

Aspheric terms along the scan line on the side - of the patent, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 1 | -2.261e-07 | 2.097e-11 | 1.996e-15 | -1.799e-19 |
| 2 | -4.199e-07 | 1.835e-11 | -6.305e-15 | 1.356e-18 |

Change of the radius or curvature across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.000203 | 2.978e-07 | 1.772e-10 | -9.362e-14 | 1.279e-17 | -0.0006447 | 1.007e-06 | -4.253e-10 | 1.438e-13 | -2.049e-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 107 | mm | 0.5 | printed | data of the first embodiment, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- K, C and D of surface 2: the signs of K, A8 and A10 are turned round here on both sides. As
  printed the focus along the scan line is 4 to 16 mm off; the related embodiment, which has nearly
  the same numbers, prints them with the other signs, and then the focus fits.
- The patent prints a0, the radius of surface 2 across the scan line on the axis, without its minus
  sign (16.106). The terms a2 to a10 go with -16.106 as they are printed: with them the focus across
  the scan line stays within 0.3 mm of the drum over the whole scan of the related embodiment.
- a6, a8 and a10 on the - side: the signs are turned round here. As printed the focus across the
  scan line is far off at the edge, with the other signs it stays within 2.1 mm.
- The patent uses this lens with the line focus a little away from the mirror face, so a small rest
  of the focus error across the scan line is meant.
- The light on the turning mirror runs together towards a point 325.6 mm behind the mirror, so the
  object distance is negative.
- Check over the whole scan up to 45.2 degrees, both sides: along the scan line the focus stays
  within 1.4 mm of the drum. Across it the focus lies between -7.7 and +0.3 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 1.47 and 1.56.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.54: the
  image lies 107.2 mm behind the lens, the drum 107.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
