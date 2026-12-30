# Laser scanning lens, 2 elements, half field 45 degrees

- lens: US5995131A/embodiment-3
- source: US5995131A
- example: Embodiment 3, Table 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

A compact f-theta lens for a laser printer, by Canon: a weak round meniscus and a toric lens of
plastic. The radius of the toric lens across the scan line changes along it. Toric surfaces give it
a different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. It is measured in the plane that contains the normal of the
  curve along the scan line. The radius cell has r, the value on the axis.

## System

- Object at a distance of -287.06 from surface 1.
- Stop: 25 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -192.19 | 5.6 | 1.5242 |  |
| 2 | sphere | -164.06 | 5.4 | air |  |
| 3 | toroid | y: 62.3395, x: -18.1836 | 9.15 | 1.5242 | asphere |
| 4 | toroid | y: 113.261, x: -10.2296 | 112.35 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -13.1335 | -1.47004E-06 | 2.19952E-10 | -8.37295E-14 | 1.39711E-17 |
| 4 | -52.2153 | -2.01508E-06 | 1.89102E-10 | -4.80242E-14 | -1.54869E-17 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 3 | 0.00498453 | 5.9193e-06 | 1.85391e-08 | -2.65573e-11 | 3.46167e-14 |
| 4 | 0.00152646 | -6.58541e-07 | -2.56142e-11 | 1.00622e-13 | -2.36684e-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the round lens (surfaces 1 and 2) |  | 1996.9 | mm | 7.99 | printed | f6 in Table 3, text.md |
| f2 | focal length of the toric lens along the scan line (surfaces 3 and 4) |  | 248.5 | mm | 0.994 | printed | f7 in Table 3, text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 112.35 | mm | 1.35 | printed | Sk in Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent calls the aspheric terms B4 to B10.
- The patent moves the toric lens by 0.4 mm along the scan line towards the light source and turns
  the toric lens by 25 minutes about the middle of surface 3. The table here has them centered.
- At 45 degrees the ray lands 106.9 mm from the middle of the line.
- The light on the turning mirror runs together towards a point 312.06 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 45 degrees: along the scan line the focus stays within 1.0 mm of the drum. Across
  it the magnification from the mirror to the drum is between 2.33 and 2.58, and the focus lies
  between -1.1 and +4.3 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.54: the
  image lies 116.6 mm behind the lens, the drum 112.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
