# Laser scanning lens with a diffractive strip, 2 elements

- lens: US6643043B2/embodiment-3
- source: US6643043B2
- example: Third embodiment, table 3, in text.md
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

An f-theta lens for a color laser printer with four drums, by Canon. A plastic toric lens stands
near the turning mirror and a long plastic strip with a diffraction grating near the drum. The
grating bends red light more than blue, the opposite of plastic, so a change of the laser wavelength
moves the four color images little against each other. Across the scan line both together image the
mirror facet onto the drum.  The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm. The Abbe number is that of the plastic for visible light.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r_x(y) = r_x (1 + D2 y² + D4 y⁴ + D6 y⁶), with
  D2e and so on for positive y and D2s for negative y, the side of the laser.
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
| 1 | toroid | y: -86.8542, x: 336.183 | 11 | 1.5306 / 55.5 | element 1, asphere |
| 2 | toroid | y: -44.5747, x: -21.4906 | 71.9 | air | asphere |
| 3 | even asphere | -271.881 | 4 | 1.5306 / 55.5 | element 2, asphere |
| 4 | sphere | infinity | 109.8 | air | diffractive |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.96906 | 1.83024E-06 | 3.99262E-10 | 2.35548E-13 | -4.32881E-17 |
| 2 | 0.0213828 | 2.11836E-06 | 9.9464E-10 | 3.98293E-13 | 2.55441E-16 |
| 3 | -46.2791 | 2.05587E-07 | -1.5206E-11 | 5.90567E-16 | -1.28251E-20 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 0.000166335 | -1.28177e-07 | 1.39166e-10 | 0.000219201 | -1.59583e-07 | 1.52979e-10 |

Diffractive terms of surface 4, in mm of light path at 0.78 µm:

| term | surface 4 |
|---|---|
| x^0 y^2 | -0.00015 |
| x^0 y^4 | 1.08606e-08 |
| x^0 y^6 | -6.03566e-13 |
| x^2 y^0 | -0.0050394 |
| x^2 y^1 | 1.53717e-06 |
| x^2 y^2 | 5.44808e-08 |
| x^2 y^3 | -8.6755e-11 |
| x^2 y^4 | 2.98778e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | beam at 45 deg | 148.5 | mm | 1.5 | printed | table 3, half of the scan width of 297 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check with real rays: the beam lands at 49.33, 98.74, 147.84 mm for 15, 30 and 45 degrees, and the
  focus along the scan line stays within 2.5 mm of the drum.
- Across the scan line the line of light on the mirror is imaged 32 mm behind the drum for the
  middle beam and -0 to 10 mm behind it at 45 degrees, in all embodiments alike.
- The table was read by an AI from the text of the patent and traced before it was taken.
