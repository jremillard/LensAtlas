# Laser scanning lens, two elements, half field 39.1 degrees

- lens: US8902440B2/table-2
- source: US8902440B2
- example: Table 2 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 250
- half_field_deg: 39.12
- wavelength_um: 0.00068
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, from the patent US8902440B2. The curves across the
scan line differ on the two sides, and the last face is not circular across the line, which evens
out the errors of a tilted polygon face.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it. y is positive on the side where the scan starts.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve across the line, z = c x²
  / (1 + sqrt(1 - c² x²)) with c = 1/Rs(y), is measured in the plane that contains the normal of the
  curve along the scan line.
- Refractive index is at 0.68 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + ...).
  The radius cell has Rs, the value on the axis. D2s and so on are for positive y, D2e and so on for
  negative y.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.

## System

- Object at infinity.
- Stop: 90 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 39.12 degrees.
- Wavelengths: 0.00068 um. The main one is 0.00068 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | 1.79364 |  |
| 2 | sphere | -226 | 32.6 | air |  |
| 3 | toroid | y: 4440, x: -79.5 | 7.5 | 1.52694 |  |
| 4 | toroid | y: -1240, x: -33.3 | 218 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 40.1 | -2.41E-07 | 1.79E-11 | -7.7E-16 | 2.31E-20 |
| 4 | -15.2 | -2.3E-07 | 1.62E-11 | -6.6E-16 | 2.11E-20 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 2.11E-04 | -2.33E-08 | 0 | 0 | 0 | 4.98E-04 | -5.72E-10 | 0 | 0 | 0 |
| 4 | 8.59E-05 | -1.36E-08 | 1.44E-12 | -9.64E-17 | 4.62E-22 | 1.89E-04 | -3.91E-08 | 6.92E-12 | -6.74E-16 | 2.66E-20 |

| term | surface 4 |
|---|---|
| x^4 y^0 | 3.3E-06 |
| x^4 y^1 | -5.77E-09 |
| x^4 y^2 | -6.12E-10 |
| x^4 y^3 | 7.28E-13 |
| x^4 y^4 | 2.51E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 250 | mm | 1.04 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of the circle around the polygon is printed as 34 mm. It is the diameter: only with a
  radius of 17 mm and five faces does the printed place of the axis bring the mirror face to the
  start of the axis.
- The terms with x^4 (M0 to M4 in the patent) make the last face slightly non-circular across the
  line, to sharpen the spots.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -39.12 to 39.12 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 0.3 to 3.1 mm in front of the drum, across it 0.3 to 3.7 mm behind the drum. The
  beam lands 170.78 and 170.80 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.69 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
