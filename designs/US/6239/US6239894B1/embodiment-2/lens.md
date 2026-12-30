# Laser scanning lens with a cylinder mirror for a slanted beam, 3 elements, half field 27 degrees

- lens: US6239894B1/embodiment-2
- source: US6239894B1
- example: Embodiment 2, Table 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, tilted and decentered, toroid or cylinder, even asphere, mirror
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 327.6
- half_field_deg: 27
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a fast laser printer, by Canon. The beam is wider than the face of the polygon
and comes from the front, at a slant of 2 degrees. A glass lens, which the beam also passes on its
way to the polygon, and a plastic lens shifted across the scan line makes good for the slant; a long
cylinder mirror images the polygon face onto the drum across the line, so that a tilted face does no
harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(Y) = Rs (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. It is measured in the plane that contains the normal of the
  curve along the scan line. The radius cell has Rs, the value on the axis.
- Refractive index is at 780 nm, the wavelength of the laser.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 16 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 27 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -57.481, x: infinity | 17 | 1.51072 |  |
| 2 | toroid | y: -55.22, x: infinity | 45.1 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the lens |
| 4 | toroid | y: 173.409, x: -98.391 | 8 | 1.5242 |  |
| 5 | toroid | y: 387.488, x: -98.478 | 0 | air |  |
| 6 | coordinate break |  | 151.24 |  | back |
| 7 | coordinate break |  | 0 |  |  |
| 8 | toroid | y: infinity, x: -285.724 | 0 | mirror |  |
| 9 | coordinate break |  | -183 |  |  |
| 10 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -13.24 | 6.258E-08 | -4.292E-12 | -1.478E-14 | 6.906E-19 |
| 5 | -28.41 | -1.282E-07 | 3.429E-11 | -1.936E-14 | 5.844E-19 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 4 | -7.124E-07 | -1.727E-08 | 6.301E-13 | -4.775E-18 | -6.944E-21 |
| 5 | 4.97E-05 | -2.322E-08 | -5.76E-13 | 4.358E-16 | -4.409E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | -4.34 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 4.34 | 0 | 0 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 0 | -44 | 0 | decenter first |
| 9 | 0 | 0 | 0 | -44 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the mirror to the drum, taken as the place where the light is sharp along the scan line | field 0 deg | 183 | mm | 1.2 | printed | Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The beam leaves the mirror face at 2 degrees across the scan line, towards positive x.
- Check over the scan of -27 to 27 degrees with a ray trace that includes all terms and the slant of
  the beam: along the scan line the focus is 0.7 mm in front of the drum to 4.2 mm behind it, across
  it 5.2 to 6.6 mm in front of the drum. The beam lands 154.97 mm from the middle at the end of the
  line, and the line is straight within 0.27 mm.
- The lens of plastic is shifted across the scan line by 4.34 mm (printed -4.34). It is taken as the
  side away from the beam: the light point is then much sharper at the ends of the line than with a
  shift to the other side.
- The mirror stands at 44 degrees (printed). The text does not say to which side it turns, which
  moves the focus across the line by about 9 mm.
- The collimator and the cylinder lens in front of the polygon are not in this table.
- Aperture: the patent prints an aperture stop of 5.14 across the scan line, in front of the
  cylinder lens that makes the line focus on the mirror face. Along the scan line the beam is wider
  than the mirror face, which cuts it.
- The table was read by an AI from the text of the patent and traced before it was taken.
