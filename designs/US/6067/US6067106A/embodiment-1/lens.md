# Laser scanning lens, 1 element, half field 45 degrees

- lens: US6067106A/embodiment-1
- source: US6067106A
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 133.69
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens with a single plastic element for a small laser printer, by Canon. The form without
a grating, to compare the others with. Across the scan line the lens images the mirror face onto the
drum, so that a tilted face does no harm. The table runs from the turning mirror to the drum.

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

## System

- Object at infinity.
- Stop: 20.915 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 49.464, x: 99.464 | 7.5 | 1.524 |  |
| 2 | toroid | y: 160.673, x: -12.589 | 125.879 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -17.5325 | -9.79528E-06 | 5.71251E-09 | 7.0303E-14 | -1.0632E-15 |
| 2 | -143.487 | -1.09382E-05 | 4.70016E-09 | -2.74757E-12 | 1.002E-15 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 1 | -9.79528E-06 | 5.71251E-09 | 7.0303E-14 | -1.0632E-15 |
| 2 | -6.44856E-06 | -1.1692E-09 | 3.12133E-12 | -1.20296E-15 |

Conic constant on the side of negative y, in place of K above:

| surface | Ke |
|---|---|
| 1 | -4.20091 |
| 2 | -7.79269 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.00165236 | -4.62943E-06 | 1.08336E-08 | -1.50624E-11 | 8.78607E-15 | 0.00124934 | 2.08457E-07 | -5.35866E-09 | 9.66153E-12 | -5.4774E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 133.69 | mm | 0.53 | printed | text.md, design data |
| h | height y of the light point on the drum | field 45 deg | 105 | mm | 1.26 | printed | printed focal length 133.69 mm times the scan angle, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 5.9 mm in front of the drum to 2.4 mm behind it, across it 0.3 to 29.6 mm behind
  the drum. The beam lands 105.43 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 6.13 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 38
  mm; that explains most of the difference.
- The grating that makes the line focus on the polygon (TABLE 2) is left out: it stands 23.913 mm in
  front of the mirror face and adds C1 = -0.0209093 times x² to the optical path, a focal length of
  23.913 mm across the scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.
