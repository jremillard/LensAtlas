# Laser scanning lens, 2 elements, 345 mm, half field 27 degrees

- lens: US6512623B1/embodiment-1
- source: US6512623B1
- example: Embodiment 1, Tables 1 and 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, tilted and decentered, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 345.05
- half_field_deg: 27
- wavelength_um: 0.655
- reading: AI

## Description

An f-theta lens for a fast laser printer for A3 paper, by Canon. The beam is wider than the face of
the small polygon with 12 faces, so the polygon can turn fast. A meniscus lens near the polygon and
a long thin plastic lens on the way to the drum, which images the polygon face onto the drum across
the scan line. The table runs from the turning mirror to the drum.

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
- Refractive index is at 655 nm, the wavelength of the laser.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 49.75 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 27 degrees.
- Wavelengths: 0.655 um. The main one is 0.655 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -208.888, x: infinity | 14.49 | 1.51389 |  |
| 2 | toroid | y: -101.443, x: infinity | 0 | air |  |
| 3 | coordinate break |  | 200.24 |  | shift of the second lens |
| 4 | toroid | y: 205.625, x: infinity | 8 | 1.52757 |  |
| 5 | toroid | y: 229.121, x: -52.2109 | 0 | air |  |
| 6 | coordinate break |  | 157.9 |  | back |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.867284 | -1.367E-07 | 1.82988E-12 | -1.88537E-16 | 3.15376E-22 |
| 5 | 1.28111 | -1.4533E-07 | 1.74547E-12 | -1.60887E-16 | -7.32867E-22 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 5 | 1.91623E-05 | -2.71883E-09 | 1.65273E-13 | -9.01664E-18 | 3.70666E-22 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 3 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -3 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 345.05 | mm | 4 | printed | f-theta coefficient, in text.md |
| h | height y of the light point on the drum | field 27 deg | 162.6 | mm | 1 | printed | half of the scanning width of 325.2 mm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The beam leaves the mirror face at 1 degree across the scan line, towards positive x.
- Check over the scan of -27 to 27 degrees with a ray trace that includes all terms and the slant of
  the beam: along the scan line the focus is 0.9 mm in front of the drum to 0.2 mm behind it, across
  it 0.2 to 1.6 mm in front of the drum. The beam lands 162.92 mm from the middle at the end of the
  line, and the line is straight within 0.23 mm.
- The space between the lenses is printed 264.24 mm. This is not right: the light is then sharp 58
  mm in front of the drum along the scan line and 16 mm in front of it across, and the end of the
  line lies at 181 mm in place of 162.6. All three come out with a space between 199 and 201 mm. It
  is taken as 200.24.
- The second lens is shifted by 3 mm across the scan line (text), here to the side of the beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
