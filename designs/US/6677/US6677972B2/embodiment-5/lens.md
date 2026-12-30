# Laser scanning lens, 2 elements with a diffractive face, half field 36 degrees

- lens: US6677972B2/embodiment-5
- source: US6677972B2
- example: Embodiment 5, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 36
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon: a lens with different curvatures in both directions,
and an element with a diffraction grating close to the drum. The two powers across the scan line are
shared so that the image of the mirror face is small, which keeps the lines even. Across the scan
line the lens images the mirror face onto the drum, so that a tilted face does no harm. The table
runs from the turning mirror to the drum.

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
  curve along the scan line. The radius cell has Rs, the value on the axis.
- Diffractive surface: it adds the optical path φ(x, y) = sum of the terms C x^m y^n, in mm at 780
  nm, first order. A negative term in x² or y² focuses. The table of the phase terms has the C.

## System

- Object at infinity.
- Stop: 28.5 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 36 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -62.22, x: -52.55 | 8 | 1.524 |  |
| 2 | toroid | y: -37.72, x: -15.63 | 57.5 | air |  |
| 3 | toroid | y: -406, x: 250 | 4 | 1.524 |  |
| 4 | sphere | infinity | 125 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.511 | 3.374E-06 | 1.68E-10 | 0 |
| 2 | -0.8873 | 2.165E-06 | 1.719E-09 | 0 |
| 3 | 28.2 | 5.962E-07 | -8.98E-11 | 8.342E-15 |

Change of the radius across the scan line:

| surface | D2 | D4 |
|---|---|---|
| 2 | 6.095E-06 | 2.434E-08 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 4 |
|---|---|
| x^0 y^2 | -1.696E-04 |
| x^0 y^4 | -1.141E-08 |
| x^0 y^6 | -3E-12 |
| x^0 y^8 | 2E-16 |
| x^0 y^10 | -7.003E-21 |
| x^2 y^0 | -0.003898 |
| x^2 y^1 | 6.286E-07 |
| x^2 y^2 | 3.485E-08 |
| x^2 y^4 | 2.123E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 125 | mm | 0.7 | printed | text.md, design data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The radius of the third face across the scan line is printed 25. It is taken as 250: the printed
  focal length 101.52 mm of the second element across the line and the printed distance -99.45 mm
  then come out; with 25 they do not.
- Half field: beyond 36 degrees the light is no longer sharp with the printed numbers.
- Check over the scan of -36 to 36 degrees with a ray trace that includes all terms: along the scan
  line the focus is 0.5 mm in front of the drum to 0.6 mm behind it, across it 4.9 mm in front of
  the drum to 10.2 mm behind it. The beam lands 115.68 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 3.28 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 11
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
