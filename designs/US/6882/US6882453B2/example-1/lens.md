# Laser scanning lens, 2 elements, 200 mm, half field 43 degrees

- lens: US6882453B2/example-1
- source: US6882453B2
- example: First example, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: even asphere, toroid or cylinder, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 43
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer that writes with several beams at once, by Pentax. A front lens
with rotational symmetry, and a rear lens close to it whose first face has another curvature across
the scan line; that one changes along the line and is not the same on the left and on the right.
Across the scan line it images the mirror face onto the drum, so that a tilted face does no harm.
The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: Cs(Y) = 1/Rs0 + D1 Y + D2 Y² + D4 Y⁴ (AS1,
  AS2 and AS4 in the patent), with Y along the scan line. The radius cell has Rs0, the value on the
  axis. The radius is measured in the plane that contains the normal of the curve along the scan
  line.

## System

- Object at infinity.
- Stop: 45 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 43 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -209.239 | 16 | 1.48617 | front lens |
| 2 | even asphere | -62.639 | 79.77 | air |  |
| 3 | toroid | y: -488.088, x: 32.779 | 7 | 1.48617 | rear lens |
| 4 | even asphere | 4586.696 | 110.38 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.20739E-07 | 1.69453E-11 | -1.36254E-14 |
| 2 | 0 | 4.50479E-07 | 7.3848E-11 | 1.13699E-14 |
| 3 | 0 | 6.44055E-08 | -8.52286E-12 | 1.95991E-16 |
| 4 | 0 | -1.12222E-07 | 2.01E-12 | -1.57552E-16 |

Change of the curvature across the scan line:

| surface | D1 | D2 | D4 |
|---|---|---|---|
| 3 | -2.06714E-06 | -1.23135E-06 | 3.72299E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.8 | printed | text.md, first example |
| h | height y of the light point on the drum | field 43 deg | 150 | mm | 1.5 | printed | half of the scanning width of 300 mm, in text.md; it belongs to 150/200 rad = 43 deg |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Check over the scan of -43 to 43 degrees with a ray trace that includes all terms: along the scan
  line the focus is 0.1 mm in front of the drum to 0.2 mm behind it, across it 0.0 to 6.2 mm in
  front of the drum. The beam lands 150.09 mm from the middle at the end of the line.
- The cylinder lens in front of the mirror is not in this table. The second example is left out:
  with its printed numbers the light is sharp across the scan line 45 mm behind the drum.
- The table was read by an AI from the text of the patent and traced before it was taken.
