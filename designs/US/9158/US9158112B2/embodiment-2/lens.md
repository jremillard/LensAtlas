# Laser scanning lens, one element, uneven scan, half field 53.5 degrees

- lens: US9158112B2/embodiment-2
- source: US9158112B2
- example: Embodiment 2, Table 2 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 97.3364
- half_field_deg: 53.516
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
- Stop: 12.5 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 53.516 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 112.482, x: -25.7382 | 7 | 1.52397 |  |
| 2 | toroid | y: -91.3138, x: -6.75366 | 105.5 | air |  |
| 3 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.35496E-05 | 7.60776E-08 | -7.34257E-11 | -3.65549E-15 | 3.95283E-17 |
| 2 | 0 | -1.28268E-05 | -7.73488E-09 | 4.05097E-11 | -2.54276E-14 | -8.22427E-18 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e | A12e |
|---|---|---|---|---|---|
| 1 | -4.61405E-05 | 1.39378E-07 | -2.21765E-10 | 1.07745E-13 | 4.21628E-17 |
| 2 | -2.04719E-05 | 1.48274E-08 | -6.94865E-12 | 5.34285E-14 | -1.11447E-16 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D12s | D2e | D4e | D6e | D8e | D10e | D12e |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.00560162 | 4.45262E-05 | -1.92213E-07 | 4.15189E-10 | -4.33308E-13 | 1.66213E-16 | -0.00348421 | 6.96891E-05 | -3.80845E-07 | 9.18186E-10 | -1.51129E-12 | 1.49392E-15 |
| 2 | 5.98926E-04 | -6.86435E-06 | 2.85804E-08 | -7.22674E-11 | 8.80508E-14 | -4.32626E-17 | 7.24819E-04 | -4.90969E-06 | 3.20408E-08 | -1.51934E-10 | 3.54085E-13 | -3.56975E-16 |

| term | surface 1 | surface 2 |
|---|---|---|
| x^2 y^1 | 1.51614E-04 | -1.54086E-05 |
| x^4 y^0 | 0.00220006 | 0.00239182 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 97.33645 | mm | 0.39 | printed | text.md, table |
| h | height y of the light point on the drum | field 53.516 deg | 107 | mm | 0.43 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: E4 of the second face for the side of negative y is printed "-490969E-06" and
  taken as -4.90969E-06. E8 of both faces for that side is missing in the text of this patent; it is
  taken from the sister patent US9669637B2, which prints the same table.
- The light point does not run at an even speed: the height is y = (K/B) tan(B θ) with K = 106 mm
  and B = 0.5, as the patent prints; at 53.516 degrees that is 106.89 mm. The electronics of the
  laser make good for it, and the lens can be thin and small.
- The patent shifts the lens by 0.08 mm along the scan line; the shift is left out here.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -53.516 to 53.516 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 7.7 to 10.3 mm in front of the drum, across it 0.6 mm in front of the drum to
  7.8 mm behind it. The beam lands 106.79 and 107.00 mm from the middle at the two ends of the line.
- The light comes to the lens slightly divergent, not parallel; that brings the focus along the line
  onto the drum.
- Across the line the drum is the image of the mirror face with a magnification of 6.16 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
