# Laser scanning lens, one element, uneven scan, half field 52.6 degrees

- lens: US9158112B2/embodiment-1
- source: US9158112B2
- example: Embodiment 1, Table 1 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 109.989
- half_field_deg: 52.598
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
- Stop: 12 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 52.598 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 137.825, x: -15.077 | 5.8 | 1.52397 |  |
| 2 | toroid | y: -97.6141, x: -5.7835 | 102.2 | air |  |
| 3 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.25357E-05 | 7.962E-08 | -8.99197E-11 | 2.00389E-14 | 2.66311E-17 |
| 2 | 0 | -1.37466E-05 | -3.18584E-09 | 4.34223E-11 | -3.77244E-14 | -5.34786E-18 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e | A12e |
|---|---|---|---|---|---|
| 1 | -4.80349E-05 | 1.37181E-07 | -2.04346E-10 | 1.02767E-13 | 1.06588E-17 |
| 2 | -2.25543E-05 | 1.30793E-08 | 3.94222E-12 | 3.89839E-14 | -1.03781E-16 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D12s | D2e | D4e | D6e | D8e | D10e | D12e |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0050155 | 4.69724E-05 | -1.83818E-07 | 3.40073E-10 | -3.38532E-13 | 1.8526E-16 | -0.00493988 | 6.47965E-05 | -3.92962E-07 | 1.02815E-09 | -1.05983E-12 | 2.09726E-16 |
| 2 | 4.08621E-04 | -6.20656E-06 | 3.33578E-08 | -8.34965E-11 | 6.82989E-14 | 5.80874E-18 | 5.19482E-04 | -6.32869E-06 | 3.83646E-08 | -1.64185E-10 | 3.1073E-13 | -2.2198E-16 |

| term | surface 1 | surface 2 |
|---|---|---|
| x^2 y^1 | -2.23544E-04 | -1.76172E-04 |
| x^4 y^0 | 0.00366753 | 0.00313747 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 109.98882 | mm | 0.44 | printed | text.md, table |
| h | height y of the light point on the drum | field 52.598 deg | 107 | mm | 0.43 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light point does not run at an even speed: the height is y = (K/B) tan(B θ) with K = 105 mm
  and B = 0.58824, as the patent prints; at 52.598 degrees that is 107.00 mm. The electronics of the
  laser make good for it, and the lens can be thin and small.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -52.598 to 52.598 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 5.4 to 6.3 mm behind the drum, across it 0.9 to 7.4 mm behind the drum. The beam
  lands 107.09 and 107.10 mm from the middle at the two ends of the line.
- The light comes to the lens slightly convergent, not parallel; that brings the focus along the
  line onto the drum.
- Across the line the drum is the image of the mirror face with a magnification of 6.30 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
