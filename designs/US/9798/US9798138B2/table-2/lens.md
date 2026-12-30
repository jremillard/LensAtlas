# Laser scanning lens with an uneven scan, two elements, 21.2 and 42.4 degrees

- lens: US9798138B2/table-2
- source: US9798138B2
- example: Second exemplary embodiment, Table 2 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 189
- half_field_deg: 42.4
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, from the patent "Optical scanning device, image
forming apparatus, and imaging optical element". The scan reaches farther on the side of the light
source than on the other side, and the lens shapes differ on the two sides, so that the printer can
be small.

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

## System

- Object at infinity.
- Stop: 27.4 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 42.4 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -38, x: -15.1 | 9.5 | 1.524 |  |
| 2 | toroid | y: -26.2, x: -16.6 | 18.7 | air |  |
| 3 | toroid | y: 999, x: 500 | 7.2 | 1.524 |  |
| 4 | toroid | y: 152, x: -30.3 | 170 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.2 | -3.8E-06 | 3.7E-09 | 0 | 0 | 0 |
| 2 | -1.6 | -5.56E-06 | -7.93E-10 | 3.4E-12 | 0 | 0 |
| 3 | -12400 | -1.66E-06 | 6.86E-10 | -1.4E-13 | 8.9E-18 | 0 |
| 4 | -104 | -2.66E-06 | 9.09E-10 | -2.65E-13 | 5.2E-17 | -5.7E-21 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -1.69E-05 | -8.06E-07 | 1.63E-09 | -1.2E-12 | 9.59E-17 | -4.99E-05 | -5.87E-07 | 1.31E-09 | -1.04E-12 | 1.19E-16 |
| 3 | 0.00115 | 1.24E-06 | 4.7E-09 | -4.27E-12 | 9.21E-16 | 0.00115 | 1.24E-06 | 4.7E-09 | -4.27E-12 | 9.21E-16 |
| 4 | 1.34E-04 | -2.03E-07 | 1.43E-10 | -4.65E-14 | 5.78E-18 | 1.34E-04 | -2.03E-07 | 1.43E-10 | -4.65E-14 | 5.78E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 189 | mm | 1.44 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The scan is not symmetric to the axis of the lens: the mirror turns 21.2 degrees to the side of
  the light source and 10.6 degrees to the other side, so the light goes from -21.2 to 42.4 degrees.
  The head names the larger angle.
- Not solved: with the numbers as printed the light is sharp along the line, but across the line it
  comes together far behind the drum, up to 290 mm at the end of the scan. Some number of the curves
  across the line (D2 to D10, or a radius r) seems to be misprinted in the text. No change of one
  number repairs it, so the numbers are kept as printed. The page image should be compared.
- The distance between the lenses is printed as "-1.870E+01". It is taken as +18.7 mm: then the
  printed focal length follows within 0.7 percent and the light is sharp along the line.
- The index is printed as 1.524.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -21.2 to 42.4 degrees with a ray trace that includes all terms, for a beam
  that is parallel along the scan line and has its line focus at the mirror: along the scan line the
  focus is 1.4 mm in front of the drum to 1.8 mm behind it, across it 5.7 to 286.3 mm behind the
  drum. The beam lands 139.95 and 69.93 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 3.15 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
