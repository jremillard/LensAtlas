# Laser scanning lens for one half of the page, one element, scan from -4.3 to 57.6 degrees

- lens: US10527963B2/table-3
- source: US10527963B2
- example: First embodiment, imaging element 61, Tables 1, 2 and 3 in text.md (element 62 of Tables 4 and 5 is the same lens for the other half)
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 90.37
- half_field_deg: 57.6
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a small laser printer, by Canon, from the patent US10527963B2. Two such lenses
stand side by side, each scans one half of the page, and one polygon mirror serves both at the same
time.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve across the line, z = c x²
  / (1 + sqrt(1 - c² x²)) with c = 1/Rs(y), is added parallel to the axis.
- Refractive index is at 790 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/Rs(y) = 1/Rs + D1 y + D2 y² + D3 y³ + ...
  (D1 is called E1 in the patent, and so on). The radius cell has Rs, the value on the axis.

## System

- Object at infinity.
- Stop: 9.5 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 57.6 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 78.4, x: -7.99 | 6.6 | 1.524 |  |
| 2 | toroid | y: -117, x: -4.37 | 86.9 | air |  |
| 3 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -163 | -4.04E-05 | 1.5E-07 | -2.59E-10 | 9.5E-14 | 2.6E-17 |
| 2 | 24.1 | -2.39E-05 | 3.42E-08 | -6.36E-11 | 2.68E-13 | -4.27E-16 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 1 | 0.00171 | -1.65E-05 | 9.22E-08 | -2.92E-10 | 3.89E-13 |
| 2 | 8.12E-04 | -5.52E-06 | 2.51E-08 | -6.67E-11 | 6.89E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 90.37 | mm | 0.59 | printed | text.md, Table 1 (imaging coefficient K) |
| h1 | height y of the light point on the drum | field 57.6 deg | 100 | mm | 0.4 | printed | text.md, Table 2 (printing area) |
| h2 | height y of the light point on the drum | field -4.29 deg | -6.777 | mm | 0.07 | printed | text.md, Table 2 (printing area) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The scan is not symmetric: the light goes from -4.29 to 57.6 degrees. The head names the larger
  angle.
- The separation element in front of the mirror (radius -21.1 mm across the line, index 2.0) is not
  part of this file. From its printed numbers the beam has its line focus 2.45 mm behind the
  mirror..
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -4.29 to 57.6 degrees with a ray trace that includes all terms, for a beam
  that is parallel along the scan line and has its line focus at the mirror (-2.45 mm in front of
  it): along the scan line the focus is 0.0 to 1.4 mm behind the drum, across it 2.5 to 9.6 mm
  behind the drum. The beam lands 100.05 and 6.72 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 7.02 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
