# Laser scanning lens, 2 elements with a diffractive face, half field 45 degrees

- lens: US6816293B2/embodiment-5
- source: US6816293B2
- example: Embodiment 5, in text.md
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
curvatures in both directions and a long plastic element with a diffraction grating. Refraction and
diffraction shift the end of the line in opposite directions when the temperature changes, so the
line keeps its length.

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
| 1 | toroid | y: -85.3751, x: 125.791 | 11 | 1.5306 |  |
| 2 | toroid | y: -45.5667, x: -23.5075 | 75 | air |  |
| 3 | toroid | y: -343.494, x: infinity | 5 | 1.5306 |  |
| 4 | sphere | infinity | 111 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.224374 | 1.94226E-06 | 8.04096E-10 | -6.6988E-13 | 1.00167E-16 |
| 2 | -0.811042 | 6.82494E-07 | 5.53491E-10 | 4.54457E-13 | -3.02377E-16 |
| 3 | -41.0368 | 2.14788E-07 | -1.99348E-11 | 1.07627E-15 | -2.82629E-20 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 2.17519E-04 | -3.46459E-08 | 5.36631E-11 | 1.42836E-04 | 4.11761E-08 | 7.7222E-12 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 4 |
|---|---|
| x^0 y^2 | -2.8E-04 |
| x^0 y^4 | 1.06258E-08 |
| x^0 y^6 | -1.41997E-12 |
| x^0 y^8 | 1.14984E-16 |
| x^0 y^10 | -4.39247E-21 |
| x^2 y^0 | -0.00511279 |
| x^2 y^1 | 1.32455E-06 |
| x^2 y^2 | 6.53368E-08 |
| x^2 y^3 | -5.97665E-11 |
| x^2 y^4 | 1.11649E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45 deg | 148.5 | mm | 1.2 | printed | half of the effective scanning width of 297 mm, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 111 | mm | 2.71 | printed | text.md, design data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 1.3 to 2.3 mm in front of the drum, across it 10.6 mm in front of the drum to
  2.4 mm behind it. The beam lands 147.90 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.78 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 8
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
