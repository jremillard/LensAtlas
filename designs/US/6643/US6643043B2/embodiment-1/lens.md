# Laser scanning lens with a diffractive strip, 2 elements

- lens: US6643043B2/embodiment-1
- source: US6643043B2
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
| 1 | toroid | y: -83.7256, x: 125.787 | 11 | 1.5306 / 55.5 | element 1, asphere |
| 2 | toroid | y: -44.6398, x: -23.397 | 75 | air | asphere |
| 3 | even asphere | -327.422 | 4 | 1.5306 / 55.5 | element 2, asphere |
| 4 | sphere | infinity | 110 | air | diffractive |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.85666 | 9.81713E-07 | -5.17945E-11 | 0 | 0 |
| 2 | -0.533951 | 1.65579E-06 | 3.79299E-10 | 0 | 0 |
| 3 | -85.2087 | 1.59236E-07 | -1.10765E-11 | 3.70722E-16 | -4.86087E-21 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 0.0001426 | 5.10858e-08 | 3.98672e-13 | 0.000214316 | -1.22319e-08 | 3.61202e-11 |

Diffractive terms of surface 4, in mm of light path at 0.78 µm:

| term | surface 4 |
|---|---|
| x^0 y^2 | -0.000172316 |
| x^0 y^4 | 1.6104e-09 |
| x^0 y^6 | -1.12978e-13 |
| x^2 y^0 | -0.0051091 |
| x^2 y^1 | 1.35226e-06 |
| x^2 y^2 | 6.65427e-08 |
| x^2 y^3 | -6.20669e-11 |
| x^2 y^4 | 1.0122e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | beam at 45 deg | 148.5 | mm | 1.5 | printed | table 1, half of the scan width of 297 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check with real rays: the beam lands at 49.36, 98.74, 147.91 mm for 15, 30 and 45 degrees, and the
  focus along the scan line stays within 2.7 mm of the drum.
- Across the scan line the line of light on the mirror is imaged 26 mm behind the drum for the
  middle beam and 4 to 14 mm behind it at 45 degrees, in all embodiments alike.
- The fourth embodiment has the same table. The second is left out: its number b2 of the grating,
  -5.04969E-03, is misprinted. It would put the focus 58 mm in front of the drum, and the printed
  ratio of the powers does not fit either.
- The table was read by an AI from the text of the patent and traced before it was taken.
