# Laser scanning lens, one element, uneven scan, half field 40.6 degrees

- lens: US9158112B2/embodiment-3
- source: US9158112B2
- example: Embodiment 3, Table 3 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 179.373
- half_field_deg: 40.6145
- wavelength_um: 0.79
- reading: AI

## Description

A single plastic lens for a laser printer, by Canon, from the patent "Light scanning apparatus with
single optical imaging element and image forming apparatus". The light point is allowed to run
faster at the ends of the line, which makes the lens thinner and sharper.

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
  The radius cell has Rs, the value on the axis. D2s and so on are for positive y, D2e and so on for
  negative y.
- Aspheric terms and K are for positive y. A4e and so on, and Ke, are for negative y.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.

## System

- Object at infinity.
- Stop: 30 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 40.6145 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 4815.84, x: -45.0311 | 7 | 1.52397 |  |
| 2 | toroid | y: -95.7535, x: -12.5397 | 213 | air |  |
| 3 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.14942E-06 | 1.06548E-09 | -1.75548E-13 | 2.92148E-17 |
| 2 | 0 | -1.14405E-06 | -1.63119E-10 | 1.89282E-13 | 6.21629E-17 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 1 | -3.35241E-06 | 3.36895E-09 | -3.2655E-12 | 9.11915E-16 |
| 2 | -2.00227E-06 | 6.70733E-10 | -2.03693E-13 | -7.25027E-16 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.38257E-04 | -8.29809E-07 | 4.72246E-09 | -6.37448E-12 | 2.51341E-15 | -0.00274633 | 1.38717E-05 | -3.69885E-08 | 4.16772E-11 | -1.57401E-14 |
| 2 | -1.41428E-05 | -5.33307E-07 | 3.39853E-10 | 3.68045E-13 | -5.52296E-16 | -3.04482E-04 | 4.52558E-07 | 1.18074E-09 | -6.02208E-12 | 4.91506E-15 |

| term | surface 1 | surface 2 |
|---|---|---|
| x^2 y^1 | -1.12962E-04 | -7.46337E-05 |
| x^4 y^0 | -2.4133E-05 | 3.80264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 179.37276 | mm | 0.72 | printed | text.md, table |
| h | height y of the light point on the drum | field 40.6145 deg | 156 | mm | 0.62 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light point does not run at an even speed: the height is y = (K/B) tan(B θ) with K = 207 mm
  and B = 0.58824, as the patent prints; at 40.615 degrees that is 155.87 mm. The electronics of the
  laser make good for it, and the lens can be thin and small.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -40.615 to 40.615 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 31.7 to 33.8 mm in front of the drum, across it 6.8 to 10.7 mm behind the drum.
  The beam lands 155.80 and 155.97 mm from the middle at the two ends of the line.
- The light comes to the lens slightly divergent, not parallel; that brings the focus along the line
  onto the drum.
- Across the line the drum is the image of the mirror face with a magnification of 6.12 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
