# Laser scanning lens, 2 elements with a diffractive face, half field 45 degrees

- lens: US6816293B2/embodiment-1
- source: US6816293B2
- example: Embodiment 1, in text.md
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
| 1 | toroid | y: -83.7256, x: 125.787 | 11 | 1.5306 |  |
| 2 | toroid | y: -44.6398, x: -23.397 | 75 | air |  |
| 3 | toroid | y: -327.422, x: infinity | 4 | 1.5306 |  |
| 4 | sphere | infinity | 110 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.85666 | 9.81713E-07 | -5.17945E-11 | 0 | 0 |
| 2 | -0.533951 | 1.65579E-06 | 3.79299E-10 | 0 | 0 |
| 3 | -85.2087 | 1.59236E-07 | -1.10765E-11 | 3.70722E-16 | -4.86087E-21 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 2.14316E-04 | -1.22319E-08 | 3.61202E-11 | 1.426E-04 | 5.10858E-08 | 3.98672E-13 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 4 |
|---|---|
| x^0 y^2 | -1.72316E-04 |
| x^0 y^4 | 1.6104E-09 |
| x^0 y^6 | -1.12978E-13 |
| x^2 y^0 | -0.0051091 |
| x^2 y^1 | 1.35226E-06 |
| x^2 y^2 | 6.65427E-08 |
| x^2 y^3 | -6.20669E-11 |
| x^2 y^4 | 1.0122E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45 deg | 148.5 | mm | 1.2 | printed | half of the effective scanning width of 297 mm, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 110 | mm | 2.61 | printed | text.md, design data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Embodiment 4 has the same lens.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 1.4 to 2.9 mm in front of the drum, across it 10.5 mm in front of the drum to
  2.4 mm behind it. The beam lands 147.91 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.78 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 8
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
