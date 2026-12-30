# Laser scanning lens, 2 elements with a diffractive face, half field 48 degrees

- lens: US6208450B1/embodiment-1
- source: US6208450B1
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 48
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon. Two lenses with a diffraction grating on one face:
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
- Diffractive surface: it adds the optical path φ(x, y) = sum of the terms C x^m y^n, in mm at 780
  nm, first order. A negative term in x² or y² focuses. The table of the phase terms has the C.

## System

- Object at infinity.
- Stop: 17.96 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 48 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -76.02769, x: -76.02769 | 5.99 | 1.5242 |  |
| 2 | toroid | y: -44.54233, x: -13.4876 | 23.27 | air |  |
| 3 | sphere | infinity | 2 | 1.5242 |  |
| 4 | sphere | infinity | 115.02 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1.47502 | 9.75346E-07 | -2.71489E-09 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 4 |
|---|---|
| x^0 y^2 | -0.00146061 |
| x^0 y^3 | 5.53243E-07 |
| x^0 y^4 | -5.10506E-07 |
| x^0 y^5 | -2.86979E-10 |
| x^0 y^6 | 2.41742E-10 |
| x^0 y^7 | 5.43721E-14 |
| x^0 y^8 | -6.1655E-14 |
| x^0 y^10 | 6.8731E-18 |
| x^2 y^0 | -0.00758992 |
| x^2 y^2 | 1.68251E-06 |
| x^2 y^3 | -1.24447E-08 |
| x^2 y^4 | -3.74903E-10 |
| x^2 y^5 | 8.86316E-12 |
| x^2 y^6 | 4.17989E-14 |
| x^2 y^7 | -2.07857E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 48 deg | 107.23 | mm | 1.29 | printed | printed f-theta coefficient 128 mm times the scan angle, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 115.02 | mm | 0.6 | printed | text.md, design data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The patent tells the f-theta coefficient, 128 mm for each radian; it is not the focal length.
- Check over the scan of -48 to 48 degrees with a ray trace that includes all terms: along the scan
  line the focus is 1.8 mm in front of the drum to 1.0 mm behind it, across it 5.6 mm in front of
  the drum to 43.7 mm behind it. The beam lands 107.32 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 5.54 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 31
  mm; that explains most of the difference.
- The text shifts the axis of the lens by 0.9 mm along the scan line against the middle of the scan,
  to the side away from the laser. Here the lens is centered.
- The table was read by an AI from the text of the patent and traced before it was taken.
