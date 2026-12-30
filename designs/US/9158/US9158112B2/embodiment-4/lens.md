# Laser scanning lens, one element, uneven scan, half field 41.8 degrees

- lens: US9158112B2/embodiment-4
- source: US9158112B2
- example: Embodiment 4, Table 4 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 239.205
- half_field_deg: 41.794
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
- Stop: 45 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 41.794 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 147.243, x: -37.6311 | 9.5 | 1.52397 |  |
| 2 | toroid | y: -824.341, x: -15.1753 | 195.5 | air |  |
| 3 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.24691E-06 | 1.30588E-10 | 1.55839E-14 | -3.96292E-18 |
| 2 | 13.3133 | -5.79789E-07 | -1.58682E-10 | 5.58243E-14 | -5.09999E-18 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 2 | -5.88546E-07 | -1.43337E-10 | 4.8597E-14 | -3.95265E-18 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.09061E-04 | 7.81797E-07 | -3.02696E-10 | 2.2229E-13 | -5.96371E-17 | 3.56826E-04 | 1.09793E-06 | -4.32447E-10 | 4.28105E-13 | -6.60837E-17 |
| 2 | 1.55923E-04 | 9.70295E-08 | -4.27306E-11 | 2.9094E-15 | 0 | 1.73693E-04 | 1.45969E-07 | -5.6097E-11 | 3.2356E-15 | 0 |

| term | surface 1 | surface 2 |
|---|---|---|
| x^4 y^0 | 1.81265E-06 | 1.85124E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 239.20466 | mm | 0.96 | printed | text.md, table |
| h | height y of the light point on the drum | field 41.794 deg | 156 | mm | 0.62 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light point does not run at an even speed: the height is y = (K/B) tan(B θ) with K = 209 mm
  and B = 0.35714, as the patent prints; at 41.794 degrees that is 156.00 mm. The electronics of the
  laser make good for it, and the lens can be thin and small.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -41.794 to 41.794 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 28.3 to 38.4 mm behind the drum, across it 1.2 to 3.7 mm behind the drum. The
  beam lands 156.01 and 155.96 mm from the middle at the two ends of the line.
- The light comes to the lens slightly convergent, not parallel; that brings the focus along the
  line onto the drum.
- Across the line the drum is the image of the mirror face with a magnification of 3.61 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
