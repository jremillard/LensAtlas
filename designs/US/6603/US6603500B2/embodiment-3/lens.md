# Laser scanning lens, 2 elements with a diffractive face, half field 45 degrees

- lens: US6603500B2/embodiment-3
- source: US6603500B2
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer or copier for A3 paper, by Canon. A lens with different
curvatures in both directions and a long plastic element with a diffraction grating, which keeps the
focus and the length of the line when the temperature changes. Across the scan line the lens images
the mirror face onto the drum, so that a tilted face does no harm. The table runs from the turning
mirror to the drum.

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
- Stop: 30 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -88.4696, x: infinity | 11 | 1.53064 |  |
| 2 | toroid | y: -46.3992, x: -25.1169 | 75 | air |  |
| 3 | toroid | y: -392.336, x: 100 | 5 | 1.53064 |  |
| 4 | sphere | infinity | 111 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.53919 | 1.16004E-06 | 1.34535E-09 | -1.08687E-12 | 1.83812E-16 |
| 2 | -0.846048 | 3.12272E-07 | 5.20228E-10 | 5.33696E-13 | -3.91099E-16 |
| 3 | -60.1601 | 2.11808E-07 | -2.03707E-11 | 1.13519E-15 | -2.89613E-20 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 1.37616E-04 | -1.79581E-08 | -2.90847E-11 | 9.05596E-05 | 2.70935E-08 | -5.09823E-11 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 4 |
|---|---|
| x^0 y^2 | -2.00698E-04 |
| x^0 y^4 | 1.44782E-08 |
| x^0 y^6 | -2.67807E-12 |
| x^0 y^8 | 2.30099E-16 |
| x^0 y^10 | -7.63301E-21 |
| x^2 y^0 | -0.00384476 |
| x^2 y^1 | 1.07962E-06 |
| x^2 y^2 | 1.75149E-07 |
| x^2 y^3 | -4.14838E-11 |
| x^2 y^4 | -1.11735E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45 deg | 148.5 | mm | 1.2 | printed | half of the effective scanning width of 297 mm, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 111 | mm | 2.93 | printed | text.md, design data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- D2 of the diffraction terms (x² y²) is printed "1.75149E-08". It is taken as 1.75149E-07: across
  the scan line the focus then stays within 7 mm of the drum, as in the other embodiments.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 1.6 to 2.5 mm in front of the drum, across it 6.9 mm in front of the drum to 0.8
  mm behind it. The beam lands 147.91 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.10 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 4
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
