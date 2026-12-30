# Laser scanning lens, 2 elements with a diffractive face, half field 45 degrees

- lens: US6724534B2/embodiment-1
- source: US6724534B2
- example: First embodiment, in text.md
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
| 1 | toroid | y: -141.591, x: 144.05 | 11 | 1.5242 |  |
| 2 | toroid | y: -61.8036, x: -25.1589 | 86 | air |  |
| 3 | sphere | infinity | 3 | 1.5242 |  |
| 4 | sphere | infinity | 110 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 5.27866 | 1.21014E-06 | 7.51335E-11 |
| 2 | -0.646577 | 4.20445E-07 | 2.81267E-10 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D2e | D4e | D6e |
|---|---|---|---|---|---|---|
| 2 | 2.46819E-04 | -9.77441E-08 | 7.36681E-11 | 1.75165E-04 | -3.02404E-08 | 3.83856E-11 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 4 |
|---|---|
| x^0 y^2 | -2.50725E-04 |
| x^0 y^4 | -4.31479E-08 |
| x^0 y^6 | 1.23655E-12 |
| x^2 y^0 | -0.0057893 |
| x^2 y^1 | -9.57598E-07 |
| x^2 y^2 | 1.15549E-07 |
| x^2 y^3 | 3.71159E-11 |
| x^2 y^4 | 1.23655E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45 deg | 148.5 | mm | 1.2 | printed | half of the effective scanning width of 297 mm, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 110 | mm | 0.73 | printed | text.md, design data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The table gives the distance of 36.4 mm from the axis of the polygon to the lens, not from its
  face. The turning point of the light, 30.4 mm in front of the lens, was found from the focus
  across the scan line.
- d4 is printed 1.23655E-12, the same number as b6. One of them may be a copy; it is taken as
  printed.
- US6452687B1 prints the same lens, there with 144.405 instead of 144.05 for the first radius across
  the line.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 0.4 mm in front of the drum to 0.6 mm behind it, across it 0.1 to 6.5 mm behind
  the drum. The beam lands 148.38 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.33 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 5
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
