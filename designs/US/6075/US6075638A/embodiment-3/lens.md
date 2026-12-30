# Laser scanning lens, 2 elements, two different halves

- lens: US6075638A/embodiment-3
- source: US6075638A
- example: Third embodiment, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 43.6
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two plastic lenses. The two halves are shaped
a little differently, to make good for the wandering reflecting point of the turning polygon. Toric
surfaces give it a different power across the scan line: there it images the mirror facet onto the
drum, so that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The two halves of the lens have different aspheric terms. A4 and so on are for the side + of the
  patent, A4e and so on for the side - of the patent.
- The radius of the last surface across the scan line changes along it: Rs(Y) = Rs + D2 Y² + D4 Y⁴ +
  D6 Y⁶ + D8 Y⁸ + D10 Y¹⁰, with Y along the scan line. Rs is the value in the radius cell. The
  radius is measured in the plane parallel to the axis. D2s and so on are for the side + of the
  patent, D2e and so on for the side - of the patent.

## System

- Object at infinity.
- Stop: 40.61 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 43.6 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -1247.368, x: -400 | 10.506 | 1.537 | asphere |
| 2 | toroid | y: -96.361, x: -80 | 50.235 | air | asphere |
| 3 | sphere | -1123.687 | 17.45 | 1.537 |  |
| 4 | toroid | y: -164.744, x: -29.02 | 97.75 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 56.885 | -5.426E-07 | 2.246E-10 | -4.415E-14 | 4.67E-18 |
| 2 | 0.3419 | -2.622E-07 | 1.311E-11 | 1.525E-14 | 2.03E-18 |

Aspheric terms along the scan line on the side - of the patent, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 1 | -5.415e-07 | 2.26e-10 | -4.418e-14 | 4.669e-18 |
| 2 | -2.55e-07 | 1.3e-11 | 1.515e-14 | 2.032e-18 |

Change of the radius or curvature across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.0004163 | 3.04e-09 | 8.338e-12 | -1.608e-15 | 9.851e-20 | -0.0004466 | 2.976e-08 | -6.806e-12 | 1.549e-15 | -1.219e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 97.75 | mm | 0.4 | printed | data of the third embodiment, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Three misprints are corrected. R3: the text prints -123.687 in one place and -1123.687 in another;
  only -1123.687 gives the printed distance to the drum. B2 on the - side is 1.3E-11 instead of
  1.300E-10, like 1.311E-11 on the + side: with the printed one the focus is 26 mm off at 33
  degrees. C2 on the + side is +1.525E-14 instead of -1.525E-14, like +1.515E-14 on the - side: with
  the printed one the focus is 39 mm off at the edge.
- Check over the whole scan up to 43.6 degrees, both sides: along the scan line the focus stays
  within 0.8 mm of the drum. Across it the focus lies between -0.4 and +0.5 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 1.05 and 1.13.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.05: the
  image lies 97.8 mm behind the lens, the drum 97.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
