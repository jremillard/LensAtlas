# Laser scanning lens, 2 elements, half field 45 degrees

- lens: US6535317B2/embodiment-3
- source: US6535317B2
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 136.237
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon. Two plastic lenses with different curvatures in both
directions; the curvature across the scan line changes along the line, so that several beams keep
the same distance from each other over the whole line. Across the scan line the lens images the
mirror face onto the drum, so that a tilted face does no harm. The table runs from the turning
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
  positive y, the start of the scan, D2e to D10e for negative y.

## System

- Object at infinity.
- Stop: 24.5 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -62.044, x: -67 | 8 | 1.5242 |  |
| 2 | toroid | y: -35.199, x: -59 | 15.37 | air |  |
| 3 | toroid | y: 88.196, x: -37.155 | 7 | 1.5242 |  |
| 4 | toroid | y: 86.7, x: -13.974 | 119.08 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.611 | 2.852E-06 | 0 | 0 | 0 |
| 2 | -2.13 | -4.482E-07 | 2.061E-09 | -2.364E-14 | 0 |
| 3 | -0.5328 | -4.527E-06 | 2.28E-09 | -7.458E-13 | 8.424E-17 |
| 4 | -16.96 | -3.217E-06 | 1.395E-09 | -3.761E-13 | 2.166E-17 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.251E-04 | 1.049E-06 | 0 | 0 | 0 | 8.251E-04 | 1.049E-06 | 0 | 0 | 0 |
| 2 | -3.492E-04 | -1.375E-06 | 2.292E-09 | 0 | 0 | -5.847E-04 | -1.466E-07 | 1.416E-09 | 0 | 0 |
| 3 | 0.003497 | 3.687E-06 | -4.778E-11 | 4.803E-14 | 1.891E-17 | 0.003497 | 3.687E-06 | -4.778E-11 | 4.803E-14 | 1.891E-17 |
| 4 | 0.001243 | -1.081E-06 | 6.651E-10 | -2.401E-13 | 3.569E-17 | 0.001243 | -1.081E-06 | 6.651E-10 | -2.401E-13 | 3.569E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 136.237 | mm | 0.54 | printed | text.md, design data |
| h | height y of the light point on the drum | field 45 deg | 107 | mm | 1.28 | printed | printed focal length 136.237 mm times the scan angle, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The text shifts the second lens by 0.3 mm along the scan line. Here it is centered.
- Check over the scan of -45 to 45 degrees with a ray trace that includes all terms: along the scan
  line the focus is 0.3 mm in front of the drum to 0.1 mm behind it, across it 5.0 mm in front of
  the drum to 11.2 mm behind it. The beam lands 107.04 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.51 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 6
  mm; that explains most of the difference.
- The radius of the second surface across the scan line is printed -67.000, the number of the first
  surface. It is taken as -59: the printed ratio of the powers of the two lenses across the scan
  line, 0.05519, then follows to the last digit (0.0124 with -67), and the focus across the line
  lies as in embodiment 1.
- The text also tilts the second lens by 20 minutes of arc in the plane of the scan, about its
  middle, with the end near the laser away from the mirror. This table leaves the tilt out.
- The table was read by an AI from the text of the patent and traced before it was taken.
