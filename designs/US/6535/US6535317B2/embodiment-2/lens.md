# Laser scanning lens, 2 elements, half field 45 degrees

- lens: US6535317B2/embodiment-2
- source: US6535317B2
- example: Embodiment 2, in text.md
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
| 1 | toroid | y: -65.605, x: -55 | 8.5 | 1.5242 |  |
| 2 | toroid | y: -36.155, x: -75 | 15.37 | air |  |
| 3 | toroid | y: 88.196, x: -37.973 | 7 | 1.5242 |  |
| 4 | toroid | y: 85.789, x: -13.727 | 119.08 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.815 | 2.936E-06 | -2.957E-11 | 0 | 0 |
| 2 | -2.081 | -2.244E-07 | 1.927E-09 | 1.417E-14 | -4.654E-18 |
| 3 | -0.4182 | -4.662E-06 | 2.351E-09 | -7.542E-13 | 8.319E-17 |
| 4 | -16.07 | -3.3E-06 | 1.445E-09 | -3.806E-13 | 2.186E-17 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.001798 | 2.163E-06 | -8.845E-10 | 0 | 0 | -0.002135 | 3.791E-06 | -2.513E-09 | 0 | 0 |
| 3 | 0.003518 | 3.625E-06 | 1.014E-09 | 4.958E-14 | 1.981E-17 | 0.003518 | 3.625E-06 | 1.014E-09 | 4.958E-14 | 1.981E-17 |
| 4 | 0.001247 | -1.046E-06 | 6.183E-10 | -2.203E-13 | 3.325E-17 | 0.001247 | -1.046E-06 | 6.183E-10 | -2.203E-13 | 3.325E-17 |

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
  line the focus is at most 1.0 mm in front of the drum, across it 5.0 mm in front of the drum to
  10.1 mm behind it. The beam lands 107.18 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.37 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 6
  mm; that explains most of the difference.
- The thickness of the first lens is printed 8.00, as in the other embodiments. It is taken as 8.5:
  the printed ratio of the powers of the two lenses along the scan line, 241929.887, then follows
  (241930.2; 240645 with 8.00), and the focus along the scan line, which was up to 6.8 mm in front
  of the drum at the ends, comes to within 1 mm. The ratio across the scan line, printed 0.08090, is
  0.0810 with 8.5 and 0.0818 with 8.00.
- The text also tilts the second lens by 20 minutes of arc in the plane of the scan, about its
  middle, with the end near the laser away from the mirror. This table leaves the tilt out.
- The table was read by an AI from the text of the patent and traced before it was taken.
