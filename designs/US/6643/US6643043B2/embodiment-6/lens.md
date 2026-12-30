# Laser scanning lens with a diffractive strip, 2 elements

- lens: US6643043B2/embodiment-6
- source: US6643043B2
- example: Sixth embodiment, table 6, in text.md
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
| 1 | toroid | y: -83.2474, x: 144.495 | 11 | 1.5831 / 30.2 | element 1, asphere |
| 2 | toroid | y: -46.6932, x: -25.3648 | 75 | air | asphere |
| 3 | even asphere | -336.204 | 5 | 1.5831 / 30.2 | element 2, asphere |
| 4 | sphere | infinity | 111 | air | diffractive |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.49053 | 1.00553E-06 | 1.45168E-09 | -1.11489E-12 | 9.69064E-17 |
| 2 | -1.38959 | -1.75207E-07 | 1.59223E-10 | 1.05725E-12 | -6.51123E-16 |
| 3 | -71.1436 | 1.91392E-07 | -1.92184E-11 | 1.14343E-15 | -3.16357E-20 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 0.000138486 | 5.58624e-08 | -1.87841e-11 | 0.000213552 | -2.26154e-08 | 2.79865e-11 |

Diffractive terms of surface 4, in mm of light path at 0.78 µm:

| term | surface 4 |
|---|---|
| x^0 y^2 | -0.0003 |
| x^0 y^4 | 3.89698e-08 |
| x^0 y^6 | -6.36212e-12 |
| x^0 y^8 | 4.84188e-16 |
| x^0 y^10 | -1.43626e-20 |
| x^2 y^0 | -0.00513463 |
| x^2 y^1 | 1.33067e-06 |
| x^2 y^2 | 6.96282e-08 |
| x^2 y^3 | -5.92953e-11 |
| x^2 y^4 | 6.55739e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | beam at 45 deg | 148.5 | mm | 1.5 | printed | table 6, half of the scan width of 297 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check with real rays: the beam lands at 49.27, 98.52, 147.48 mm for 15, 30 and 45 degrees, and the
  focus along the scan line stays within 3.9 mm of the drum.
- Across the scan line the line of light on the mirror is imaged 25 mm behind the drum for the
  middle beam and 4 to 14 mm behind it at 45 degrees, in all embodiments alike.
- The first radius across the scan line is printed -144.495. With the plus sign the focus across the
  scan line lies where it does in the other embodiments, with the minus sign 100 mm farther away.
  The sign is corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
