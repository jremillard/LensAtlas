# Laser scanning lens, one element, uneven scan, half field 41.2 degrees

- lens: US9158112B2/embodiment-5
- source: US9158112B2
- example: Embodiment 5, Table 5 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 237.227
- half_field_deg: 41.23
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
- Stop: 43 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 41.23 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 195.446, x: -64.2073 | 9.5 | 1.52397 |  |
| 2 | toroid | y: -336.241, x: -16.7881 | 197.5 | air |  |
| 3 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.21721E-06 | 1.03691E-10 | 9.42811E-15 | -3.66316E-18 |
| 2 | 15.6919 | -5.36056E-07 | -1.94373E-10 | 5.57633E-14 | -1.02588E-17 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 1 | -1.32842E-06 | 1.68496E-10 | 3.3201E-15 | -2.69925E-18 |
| 2 | -6.45515E-07 | -1.31427E-10 | 3.81099E-14 | -3.74617E-18 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.56075E-04 | 2.19802E-06 | -2.13233E-09 | 1.73592E-12 | -5.22891E-16 | -3.59904E-04 | 3.32675E-06 | -3.65733E-09 | 3.70292E-12 | -1.3135E-15 |
| 2 | 5.36364E-05 | 1.54594E-07 | -4.69246E-11 | -6.17186E-15 | -9.68623E-19 | 7.70465E-05 | 2.96233E-07 | -1.67965E-10 | 1.5727E-14 | 1.10029E-18 |

| term | surface 1 | surface 2 |
|---|---|---|
| x^4 y^0 | -1.3107E-04 | -6.4255E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 237.22689 | mm | 0.95 | printed | text.md, table |
| h | height y of the light point on the drum | field 41.23 deg | 156 | mm | 0.62 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light point does not run at an even speed: the height is y = (K/B) tan(B θ) with K = 210 mm
  and B = 0.45455, as the patent prints; at 41.23 degrees that is 156.75 mm. The electronics of the
  laser make good for it, and the lens can be thin and small.
- The patent shifts the lens by 0.1 mm along the scan line; the shift is left out here.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -41.23 to 41.23 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 29.2 to 35.9 mm behind the drum, across it 4.2 mm in front of the drum to 5.1 mm
  behind it. The beam lands 155.98 and 155.96 mm from the middle at the two ends of the line.
- The light comes to the lens slightly convergent, not parallel; that brings the focus along the
  line onto the drum.
- Across the line the drum is the image of the mirror face with a magnification of 3.94 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
