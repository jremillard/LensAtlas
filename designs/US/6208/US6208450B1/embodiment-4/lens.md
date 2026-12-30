# Laser scanning lens, 2 elements with a diffractive face, half field 45 degrees

- lens: US6208450B1/embodiment-4
- source: US6208450B1
- example: Embodiment 4, in text.md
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
- The radius across the scan line changes along it: Rs(Y) = Rs (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. It is measured in the plane that contains the normal of the
  curve along the scan line. The radius cell has Rs, the value on the axis.
- Aspheric terms A4 to A10 and K are for positive y. Where the other half differs, A4e to A10e and
  Ke are for negative y.
- Diffractive surface: it adds the optical path φ(x, y) = sum of the terms C x^m y^n, in mm at 780
  nm, first order. A negative term in x² or y² focuses. The table of the phase terms has the C.

## System

- Object at infinity.
- Stop: 25.34 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -136.72, x: -136.72 | 5.6 | 1.5242 |  |
| 2 | toroid | y: -128.28, x: -128.28 | 5.06 | air |  |
| 3 | toroid | y: 50.36, x: -15.38 | 8 | 1.5242 |  |
| 4 | toroid | y: 60.45, x: -12.47 | 113.5 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -14.4 | -1.63E-06 | 5.32E-10 | -7.61E-14 | 1.76E-17 |
| 4 | -20.7 | -1.95E-06 | 5.98E-10 | -1.71E-13 | 4.36E-17 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 3 | -1.63E-06 | 5.32E-10 | -7.61E-14 | 1.78E-17 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 3 | 0.00484 | 4.47E-06 | 1.71E-09 | -1.06E-11 | 1.18E-14 |
| 4 | 0.00225 | -9.24E-07 | -4.66E-10 | 8.99E-13 | -3E-16 |

Diffractive surface, terms of the optical path that it adds:

| term | surface 4 |
|---|---|
| x^0 y^2 | -0.00106 |
| x^0 y^3 | -4.91E-07 |
| x^0 y^4 | 1.08E-08 |
| x^0 y^5 | 7.09E-11 |
| x^0 y^6 | 1.06E-11 |
| x^0 y^8 | -6.26E-15 |
| x^2 y^0 | -0.00682 |
| x^2 y^2 | 5.71E-07 |
| x^2 y^3 | -1.05E-08 |
| x^2 y^4 | 1.77E-10 |
| x^2 y^5 | 9.34E-12 |
| x^2 y^6 | -7.44E-14 |
| x^2 y^7 | -2.08E-15 |
| x^2 y^8 | 1.21E-17 |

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
- The patent tells the f-theta coefficient, 136 mm for each radian; it is not the focal length.
- The patent says that the collimator makes a converging beam. How strongly is not printed: with a
  beam that would meet about 350 mm behind the turning mirror along the scan line the light is sharp
  on the drum over the whole line. The check below uses this. For a parallel beam the focus is about
  40 to 95 mm behind the drum.
- B4 of the third face for the side of negative y is printed -1.63E-08. It is taken as -1.63E-06,
  the power of ten of the other side; with the printed number the light is not sharp there.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 1.7 to 6.6 mm behind the drum, across it 1.8 mm in front of the drum to 3.0 mm
  behind it. The beam lands 106.47 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.56 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 7
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
