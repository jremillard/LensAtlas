# Laser scanning lens, 2 elements with a diffractive face, half field 45 degrees

- lens: US6215574B1/embodiment-3
- source: US6215574B1
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, diffractive, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer that writes with several beams at once, by Canon. Two lenses; a
diffraction grating on one face keeps the length of the scan line the same for lasers of slightly
different color. Across the scan line the lens images the mirror face onto the drum, so that a
tilted face does no harm. The table runs from the turning mirror to the drum.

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
- Stop: 25 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -78.8, x: -78.8 | 5.6 | 1.5242 |  |
| 2 | toroid | y: -69.51, x: -69.51 | 5.4 | air |  |
| 3 | toroid | y: 51.72, x: -80.65 | 8 | 1.5242 |  |
| 4 | toroid | y: 72.08, x: -18.63 | 113.5 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -10.9 | -1.44E-06 | 4.78E-10 | -2.96E-14 | 5.67E-18 |
| 4 | -24.1 | -1.99E-06 | 4.46E-10 | -4.12E-14 | 1.97E-17 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 3 | 0.0047 | 2.24E-05 | -4.17E-08 | -1.07E-11 | 2.85E-14 |
| 4 | 0.00142 | -1.16E-06 | -6.86E-10 | 1.36E-12 | -4.43E-16 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 2 | surface 4 |
|---|---|---|
| x^0 y^2 |  | -7.46E-05 |
| x^2 y^0 | -0.00769 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45 deg | 106.81 | mm | 1.28 | printed | printed f-theta coefficient 136 mm times the scan angle, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The patent says that the collimator makes a converging beam. How strongly is not printed: with a
  beam that would meet about 350 mm behind the turning mirror along the scan line the light is sharp
  on the drum over the whole line. The check below uses this. For a parallel beam the focus is about
  40 to 95 mm behind the drum.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 2.1 to 7.5 mm behind the drum, across it 4.7 mm in front of the drum to 5.2 mm
  behind it. The beam lands 106.64 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 3.33 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 11
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
