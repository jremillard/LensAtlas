# Laser scanning lens with slanted beams, two elements, half field 30 degrees

- lens: US12500983B2/table-6
- source: US12500983B2
- example: Table 6 in text.md, lens 72b with the half b of the first lens
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 210
- half_field_deg: 30
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a color laser printer, by Canon, from the patent US12500983B2. Beams slanted by
3 degrees up and down share one polygon mirror. The faces are tilted across the line, by an angle
that changes along the line, to keep reflections between the lenses away from the drums.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it. y is positive on the side of the light source.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve across the line, z = c x²
  / (1 + sqrt(1 - c² x²)) with c = 1/Rs(y), is added parallel to the axis.
- Refractive index is at 790 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + ...).
  The radius cell has Rs, the value on the axis.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 20 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 30 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -38.792, x: 20 | 5 | 1.528 |  |
| 2 | toroid | y: -29.471, x: 20 | 79.1 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -1848.146, x: 50.382 | 4.5 | 1.528 |  |
| 5 | toroid | y: 1487.475, x: -75.958 | 0 | air |  |
| 6 | coordinate break |  | 131.4 |  | back |
| 7 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.552 | 6.358E-06 | -1.218E-08 | 1.345E-11 | 0 |
| 2 | -1.312 | 8.02E-09 | -3.955E-09 | -1.42E-12 | 4.84E-15 |
| 5 | -2877.641 | -2.44E-07 | 2.272E-11 | -1.674E-15 | 5.532E-20 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | -4.004E-04 | 7.394E-07 | 1.875E-09 | 0 | 0 |
| 5 | 1.51E-04 | 2.517E-09 | 1.874E-12 | -3.917E-16 | 3.122E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 5 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -5 | 0 | 0 | 0 | 0 | decenter first |

| term | surface 1 | surface 2 | surface 4 | surface 5 |
|---|---|---|---|---|
| x^1 y^0 | -2.194E-05 | -2.051E-05 | 0.1046 | 0.04 |
| x^1 y^1 | 0 | 0 | 1.412E-05 | 1.858E-05 |
| x^1 y^2 | -9.715E-05 | -1.118E-04 | -9.546E-05 | -8.59E-05 |
| x^1 y^3 | 0 | 0 | 5.713E-08 | 5.066E-08 |
| x^1 y^4 | 7.973E-07 | 4.221E-07 | 2.243E-08 | 2.136E-08 |
| x^1 y^5 | 0 | 0 | -2.991E-11 | -2.391E-11 |
| x^1 y^6 | 4.2E-10 | 1.112E-09 | -2.296E-12 | -3.837E-12 |
| x^1 y^7 | 0 | 0 | 6.926E-15 | 4.662E-15 |
| x^1 y^8 | 0 | 0 | -7.773E-16 | 1.809E-16 |
| x^1 y^9 | 0 | 0 | -7.033E-19 | -2.201E-19 |
| x^1 y^10 | 0 | 0 | 1.29E-19 | 8.824E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 210 | mm | 1.83 | printed | text.md, Table 6 (f-theta coefficient) |
| h | height y of the light point on the drum | field 30 deg | 110 | mm | 0.75 | printed | text.md, Table 6 (effective scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 2: the term x^1 y^2 is printed as +1.118E-04 for the half b of the lens. It is taken as
  -1.118E-04, with the sign of the other terms of that half. With it the light is sharp along the
  line within 0.2 mm up to 15 degrees; as printed it is 10 to 14 mm off even on the axis.
- The second lens is shifted by 5 mm across the line, as printed ("Z shift"), towards the slanted
  beam. The directions of slant and shift follow from the trace.
- The other half (lens 72a, half a) is the mirror image for the beams from the other side: the terms
  x^1 y^n have the other sign.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -30 to 30 degrees with a ray trace that includes all terms, for a beam that
  is parallel along the scan line and has its line focus at the mirror: along the scan line the
  focus is 0.2 mm in front of the drum to 6.2 mm behind it, across it 4.1 mm in front of the drum to
  0.1 mm behind it. The beam lands 110.62 and 110.59 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.26 in the
  middle.
- The light meets the mirror slanted by 3 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 3°, sin a, cos a). The light
  points form a line 7.06 to 8.80 mm beside the axis; this small bend shows that the tilting terms
  are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
