# Laser scanning lens, 2 elements with a diffractive face, half field 45 degrees

- lens: US6724534B2/embodiment-3
- source: US6724534B2
- example: Third embodiment, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, diffractive, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer or copier for A3 paper, by Canon. A lens with different
curvatures in both directions and a long plastic element with a diffraction grating. The patent uses
it in a color printer and turns the whole unit a little to make the lines of all colors lie on each
other. Across the scan line the lens images the mirror face onto the drum, so that a tilted face
does no harm. The table runs from the turning mirror to the drum.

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
- Diffractive surface: it adds the optical path φ(x, y) = sum of the terms C x^m y^n, in mm at 780
  nm, first order. A negative term in x² or y² focuses. The table of the phase terms has the C.

## System

- Object at infinity.
- Stop: 30.4 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -106.291, x: 155.072 | 11 | 1.5242 |  |
| 2 | toroid | y: -53.7548, x: -24.0083 | 90.5 | air |  |
| 3 | toroid | y: -433.451, x: infinity | 4 | 1.5242 |  |
| 4 | toroid | y: -1727.97, x: infinity | 104.5 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.331352 | 1.3003E-06 | -7.62356E-11 |
| 2 | -0.934202 | 2.51064E-07 | 2.80118E-10 |
| 3 | -1.19232 | 3.14632E-08 | 1.09311E-12 |
| 4 | 6.06107 | -5.49468E-08 | 3.42409E-12 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 2.23682E-04 | -1.29434E-08 | 2.62146E-11 | 1.47931E-04 | 5.78375E-08 | -1.06573E-11 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 4 |
|---|---|
| x^0 y^2 | -5.79065E-04 |
| x^0 y^4 | -1.13552E-08 |
| x^0 y^6 | 3.5943E-13 |
| x^2 y^0 | -0.00573306 |
| x^2 y^1 | -9.14465E-07 |
| x^2 y^2 | 8.78326E-08 |
| x^2 y^3 | 3.06812E-11 |
| x^2 y^4 | -8.98137E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45 deg | 148.5 | mm | 1.2 | printed | half of the effective scanning width of 297 mm, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 104.5 | mm | 0.67 | printed | text.md, design data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The table gives the distance of 36.4 mm from the axis of the polygon to the lens, not from its
  face. The turning point of the light, 30.4 mm in front of the lens, was found from the focus
  across the scan line.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 0.2 to 0.6 mm behind the drum, across it 4.0 mm in front of the drum to 1.4 mm
  behind it. The beam lands 148.31 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.33 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 5
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
