# Laser scanning lens, 1 element, half field 40.9 degrees

- lens: US6825870B2/embodiment-3
- source: US6825870B2
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 147.87
- half_field_deg: 40.9
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon. The curvature across the scan line changes along the
line in such a way that the best focus, with the wavefront errors counted in, lies on the drum over
the whole line. Across the scan line the lens images the mirror face onto the drum, so that a tilted
face does no harm. The table runs from the turning mirror to the drum.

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

## System

- Object at infinity.
- Stop: 51.45 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 40.9 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 427.4, x: infinity | 17.9 | 1.53064 |  |
| 2 | toroid | y: -94.7135, x: -23.2654 | 147.28 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.71366 | -1.85091E-07 | 3.44576E-11 | -6.8242E-15 | 7.1065E-19 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D2e | D4e | D6e | D8e |
|---|---|---|---|---|---|---|---|---|
| 2 | 5.9123E-05 | 1.20544E-08 | -5.68487E-12 | 1.15867E-15 | 7.0923E-05 | -1.68605E-09 | -3.29865E-13 | 4.5421E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 147.28 | mm | 1.87 | printed | text.md, design data |
| h | height y of the light point on the drum | field 40.9 deg | 107 | mm | 1.2 | printed | half of the effective scanning width of 214 mm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Check over the scan of -40.9 to 40.9 degrees with a ray trace that includes all terms: along the
  scan line the focus is 1.6 to 2.1 mm in front of the drum, across it 3.8 to 7.0 mm in front of the
  drum. The beam lands 106.25 mm from the middle at the end of the line.
- Across the scan line the drum is the image of the mirror face with a magnification of 2.27 in the
  middle. A shift of the face by 1 mm, as it happens when the polygon turns, moves this focus by 5
  mm; that explains most of the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
