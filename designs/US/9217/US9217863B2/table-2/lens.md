# Laser scanning lens, two elements, line 335 mm wide, half field 48 degrees

- lens: US9217863B2/table-2
- source: US9217863B2
- example: First embodiment, Tables 2A and 2B in text.md (Tables 5A and 5B print the same lens again)
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 48
- wavelength_um: 0.67
- reading: AI

## Description

An f-theta lens for a laser printer with 32 light points, by Canon, from the patent US9217863B2.
Both elements are plastic toroids.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it. y is positive on the side of the light source.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve across the line, z = c x²
  / (1 + sqrt(1 - c² x²)) with c = 1/Rs(y), is measured in the plane that contains the normal of the
  curve along the scan line.
- Refractive index is at 670 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it. For surface 3: 1/Rs(y) = 1/Rs + D2 y² + D4 y⁴
  + D6 y⁶ + ... For surface 4: Rs(y) = Rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + ...). The radius cell has Rs,
  the value on the axis. D2s and so on are for positive y, D2e and so on for negative y.
- Aspheric terms and K are for positive y. A4e and so on, and Ke, are for negative y.

## System

- Object at infinity.
- Stop: 26.5 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 48 degrees.
- Wavelengths: 0.67 um. The main one is 0.67 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -71.2389, x: -1000 | 9.6 | 1.5273 |  |
| 2 | toroid | y: -41.498, x: -1000 | 67.9 | air |  |
| 3 | toroid | y: -824.438, x: -100 | 5.5 | 1.5273 |  |
| 4 | toroid | y: 768, x: -23.6478 | 126.74 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.1768 | 3.69128E-06 | 8.27275E-11 | 1.9563E-13 | 3.54758E-17 |
| 2 | 0.0642947 | 2.77878E-06 | 1.1798E-09 | 2.1027E-13 | 2.07452E-16 |
| 4 | -589.704 | -2.57008E-07 | 2.17131E-11 | -1.47843E-15 | 4.78126E-20 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 2 | 2.77878E-06 | 1.1798E-09 | 2.17551E-13 | 2.02442E-16 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | 2.45E-06 | -1.68E-10 | 0 | 0 | 0 |
| 4 | 7.00884E-05 | -1.56168E-08 | 2.15646E-12 | -1.6859E-16 | 5.61186E-21 | 1.25282E-04 | -1.52826E-08 | 2.83271E-12 | -3.04294E-16 | 1.06411E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 2.43 | printed | text.md, Table 2A (f-theta coefficient k) |
| h | height y of the light point on the drum | field 48 deg | 167.5 | mm | 0.67 | printed | text.md, Table 2A (half of the scanning width W) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4: the term of the 8th order along the line is printed as -1.47843E-11. It is taken as
  -1.47843E-15. As printed, the light is lost by total reflection from 24 degrees on; with E-15 the
  ends of the line lie 167.5 mm from the middle, as the scanning width of 335 mm asks.
- Surface 4: D6 on the side opposite to the light source is printed as 2.83271E+12. It is taken as
  2.83271E-12, like its partner 2.15646E-12.
- The text gives the change of the radius (formula 8) for the first face of the second lens and the
  change of the curvature (formula 10) for its last face. The two are exchanged: only with the
  curvature for surface 3 and the radius for surface 4 is the light across the line sharp, with all
  printed numbers.
- Tables 5A and 5B repeat the lens with 126.67 mm in place of 126.74 mm to the drum and an f-theta
  coefficient of 200.18 mm.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Check over the scan of -48 to 48 degrees with a ray trace that includes all terms, for a beam that
  is parallel along the scan line and has its line focus at the mirror: along the scan line the
  focus is 2.8 to 13.2 mm in front of the drum, across it 4.0 mm in front of the drum to 0.1 mm
  behind it. The beam lands 167.51 and 167.53 mm from the middle at the two ends of the line.
- The light comes to the lens slightly divergent, not parallel; that brings the focus along the line
  onto the drum.
- Across the line the drum is the image of the mirror face with a magnification of 1.19 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
