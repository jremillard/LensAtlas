# Laser scanning lens, 1 element with a diffractive face, half field 48 degrees

- lens: US6208450B1/embodiment-3
- source: US6208450B1
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, diffractive, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 48
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon. A single lens with a diffraction grating on one face:
the grating takes over a part of the power, and makes good for the change of the focus with
temperature and wavelength. Across the scan line the lens images the mirror face onto the drum, so
that a tilted face does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(Y) = Rs (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. It is measured in the plane that contains the normal of the
  curve along the scan line. The radius cell has Rs, the value on the axis. D2s to D10s are for
  positive y, the side opposite to the laser, D2e to D10e for negative y.
- Aspheric terms A4 to A10 and K are for positive y. Where the other half differs, A4e to A10e and
  Ke are for negative y.
- Diffractive surface: it adds the optical path φ(x, y) = sum of the terms C x^m y^n, in mm at 780
  nm, first order. A negative term in x² or y² focuses. The table of the phase terms has the C.

## System

- Object at infinity.
- Stop: 36.15 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 48 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 7512.98265, x: infinity | 10.85 | 1.5242 |  |
| 2 | toroid | y: -127.19008, x: -27.9551 | 123.41 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 4.6336 | -2.53196E-08 | -2.53856E-11 | 1.26193E-13 | -1.42922E-17 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 2 | 9.66344E-08 | 1.88993E-11 | 9.57005E-14 | -1.19288E-17 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D2e | D4e | D6e | D8e |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.45544E-04 | -8.20246E-08 | -2.15953E-11 | 2.30087E-14 | 2.45544E-04 | -2.31016E-08 | -5.13069E-11 | 2.28648E-14 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 1 |
|---|---|
| x^0 y^2 | -0.00189887 |
| x^0 y^3 | 1.42835E-06 |
| x^0 y^4 | 4.35042E-07 |
| x^0 y^5 | 5.18062E-10 |
| x^0 y^6 | -1.33273E-10 |
| x^0 y^7 | -3.7092E-13 |
| x^0 y^8 | -1.09236E-14 |
| x^0 y^9 | 3.73701E-17 |
| x^0 y^10 | 1.02263E-17 |
| x^2 y^0 | -0.00740796 |
| x^2 y^2 | 1.52237E-06 |
| x^2 y^3 | 3.78908E-09 |
| x^2 y^4 | 3.52974E-10 |
| x^2 y^5 | -2.64947E-12 |
| x^2 y^6 | -2.914E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 48 deg | 107.23 | mm | 1.29 | printed | printed f-theta coefficient 128 mm times the scan angle, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 123.41 | mm | 0.6 | printed | text.md, design data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The patent tells the f-theta coefficient, 128 mm for each radian; it is not the focal length.
- Check over the scan of -48 to 48 degrees with a ray trace that includes all terms: along the scan
  line the focus is 1.3 mm in front of the drum to 0.6 mm behind it, across it 3.3 mm in front of
  the drum to 19.8 mm behind it. The beam lands 107.06 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 3.63 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 13
  mm; that explains most of the difference.
- The text shifts the axis of the lens by 0.7 mm along the scan line against the middle of the scan,
  to the side away from the laser. Here the lens is centered.
- The table was read by an AI from the text of the patent and traced before it was taken.
