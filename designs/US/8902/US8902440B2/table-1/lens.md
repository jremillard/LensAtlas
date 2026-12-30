# Laser scanning lens, two elements, half field 34.3 degrees

- lens: US8902440B2/table-1
- source: US8902440B2
- example: Table 1 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 272
- half_field_deg: 34.32
- wavelength_um: 0.00067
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
- Refractive index is at 0.67 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + ...).
  The radius cell has Rs, the value on the axis. D2s and so on are for positive y, D2e and so on for
  negative y.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.

## System

- Object at infinity.
- Stop: 45 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 34.32 degrees.
- Wavelengths: 0.00067 um. The main one is 0.00067 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -105, x: -1000 | 9 | 1.527275 |  |
| 2 | toroid | y: -60, x: -1000 | 92.3 | air |  |
| 3 | toroid | y: -1000, x: 167 | 5 | 1.527275 |  |
| 4 | toroid | y: -2.79E+26, x: -55.8 | 175 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -18.1 | -2.24E-06 | 1.84E-09 | -5.98E-13 | 6.36E-17 |
| 2 | -0.928 | -4.71E-07 | 1.49E-10 | 3.2E-13 | -1.16E-16 |
| 4 | -1990000 | -1.09E-07 | 4.59E-12 | -1.82E-16 | 4.23E-21 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 1.33E-04 | 1.71E-08 | -6.75E-12 | 1.21E-15 | -5.4E-20 | -1.76E-04 | 5.64E-08 | -1.09E-11 | 9.15E-16 | -2.79E-20 |
| 4 | 2.6E-08 | 1.27E-10 | -1.37E-14 | 2.23E-18 | -1.33E-22 | 1.84E-06 | -2.89E-10 | 2.95E-14 | 5.35E-19 | -9.04E-23 |

| term | surface 4 |
|---|---|
| x^4 y^0 | 3.03E-06 |
| x^4 y^1 | -1.26E-08 |
| x^4 y^2 | -3.67E-10 |
| x^4 y^3 | -5.83E-13 |
| x^4 y^4 | 1.68E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 272 | mm | 1.09 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of the circle around the polygon is printed as 34 mm. It is the diameter: only with a
  radius of 17 mm and five faces does the printed place of the axis bring the mirror face to the
  start of the axis.
- Surface 3: D4 on the side where the scan starts is printed as -1.71E-08. It is taken as +1.71E-08,
  with the sign of its partner 5.64E-08. The light across the line is then sharp within 1.5 mm up to
  30 degrees and 6 mm at the end; as printed it is up to 55 mm off.
- Not solved: on the side where the scan ends the light across the line comes together up to 80 mm
  in front of the drum. D2 of surface 3 on that side, -1.76E-04, does not fit; a value near +7.6E-05
  would bring the light to the drum within 4 mm. The printed number is kept.
- Surface 4 has a radius of -2.79E26 along the line: a plane with aspheric terms.
- The terms with x^4 (M0 to M4 in the patent) make the last face slightly non-circular across the
  line, to sharpen the spots.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -34.32 to 34.32 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 0.7 mm in front of the drum to 0.5 mm behind it, across it 81.3 mm in front of
  the drum to 6.7 mm behind it. The beam lands 162.56 and 162.56 mm from the middle at the two ends
  of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.21 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
