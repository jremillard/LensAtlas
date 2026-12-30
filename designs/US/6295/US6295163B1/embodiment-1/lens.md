# Laser scanning lens with a diffractive strip, 2 elements

- lens: US6295163B1/embodiment-1
- source: US6295163B1
- example: First embodiment, table 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon. A plastic toric lens stands near the turning mirror
and a long plastic strip with a diffraction grating near the drum. The grating bends red light more
than blue, the opposite of plastic, so a change of the temperature of lens and laser moves the focus
little. Across the scan line both together image the mirror facet onto the drum.  The table runs
from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r_x(y) = r_x (1 + D2 y² + D4 y⁴ + D6 y⁶), with
  D2s and so on for positive y, the side of the laser, and D2e for the other side.
- Diffractive surface: it adds the light path in mm that the last table gives, the sum of its
  numbers times x^m y^n, in the first order at 780 nm. A negative number at x² or y² brings light
  together.

## System

- Object at infinity.
- Stop: 30 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -141.591, x: 144.405 | 11 | 1.5242 | element 1, asphere |
| 2 | toroid | y: -61.8036, x: -25.1589 | 86 | air | asphere |
| 3 | sphere | infinity | 3 | 1.5242 | element 2 |
| 4 | sphere | infinity | 110 | air | diffractive |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 5.27866 | 1.21014E-06 | 7.51335E-11 |
| 2 | -0.646577 | 4.20445E-07 | 2.81267E-10 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 0.000175165 | -3.02404e-08 | 3.83856e-11 | 0.000246819 | -9.77441e-08 | 7.36681e-11 |

Diffractive terms of surface 4, in mm of light path at 0.78 µm:

| term | surface 4 |
|---|---|
| x^0 y^2 | -0.000250725 |
| x^0 y^4 | -4.31479e-08 |
| x^0 y^6 | 1.23655e-12 |
| x^2 y^0 | -0.0057893 |
| x^2 y^1 | -9.57598e-07 |
| x^2 y^2 | 1.15549e-07 |
| x^2 y^3 | 3.71159e-11 |
| x^2 y^4 | 1.23655e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | beam at 45 deg | 148.5 | mm | 1.5 | printed | table 1, half of the scan width of 297 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent prints 36.4 mm from the axis of the polygon mirror to surface 1. A sister patent,
  US6643043B2, prints 30.0 mm for the same mirror and lens, counted from the face of the polygon.
  That is used here: with it the line of light on the mirror is imaged onto the drum within 3.2 mm
  for the middle beam, with 36.4 mm not.
- Check with real rays: the beam lands at 49.41, 99.15, 148.38 mm for 15, 30 and 45 degrees, and the
  focus along the scan line stays within 0.6 mm of the drum. The grating is on the second face of
  the strip, as the sister patent says.
- The number at x² y⁴ (d4) is printed 1.23655E-12, the same as the one at y⁶ (b6). A sister patent,
  US6366386B1, has another sign there. It looks like a slip, but it is kept.
- The second embodiment has the same numbers, with other walls of the grating.
- The table was read by an AI from the text of the patent and traced before it was taken.
