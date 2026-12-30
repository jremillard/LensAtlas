# Laser scanning lens, 2 elements, 345 mm, half field 27 degrees

- lens: US6512623B1/embodiment-4
- source: US6512623B1
- example: Embodiment 4, Tables 7 and 8, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 345.05
- half_field_deg: 27
- wavelength_um: 0.655
- reading: AI

## Description

An f-theta lens for a fast laser printer for A3 paper, by Canon. The beam is wider than the face of
the small polygon with 12 faces, so the polygon can turn fast. A meniscus lens near the polygon and
a long thin plastic lens on the way to the drum, which images the polygon face onto the drum across
the scan line. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(Y) = Rs (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. It is measured in the plane that contains the normal of the
  curve along the scan line. The radius cell has Rs, the value on the axis. D2s to D10s are for
  positive y, D2e to D10e for negative y.
- Refractive index is at 655 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: 90 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 27 degrees.
- Wavelengths: 0.655 um. The main one is 0.655 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -297.191, x: infinity | 13.05 | 1.52757 |  |
| 2 | toroid | y: -114.892, x: infinity | 180 | air |  |
| 3 | toroid | y: -281.732, x: -1555150 | 10 | 1.52757 |  |
| 4 | toroid | y: -279.38, x: -55.8113 | 168.23 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.3192 | 5.32882E-08 | -5.1767E-12 | -4.67834E-17 | -2.20356E-19 |
| 2 | -0.654838 | 8.0987E-09 | -5.32109E-12 | -1.62866E-15 | 4.67244E-20 |
| 3 | -0.951624 | -6.87744E-08 | 4.91293E-12 | 2.0851E-20 | -2.26116E-29 |
| 4 | 1.52212 | -8.59772E-08 | 5.60208E-12 | -1.23912E-20 | 2.17352E-30 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 1 | -1.52977E-07 | 1.96811E-11 | -4.85834E-16 | -7.00901E-19 |
| 2 | -1.11692E-07 | 1.22935E-12 | -5.43268E-16 | -1.40941E-19 |
| 3 | -3.78147E-08 | 3.91111E-12 | 9.03403E-17 | -2.42467E-23 |
| 4 | -6.64916E-08 | 5.60082E-12 | -1.0147E-17 | 3.09047E-21 |

Conic constant on the side of negative y, in place of K above:

| surface | Ke |
|---|---|
| 1 | -1.25932 |
| 2 | -0.493274 |
| 3 | -0.186102 |
| 4 | 1.08114 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1997.83 | 20.88 | 0 | 0 | 0 | 1997.83 | 20.88 | 0 | 0 | 0 |
| 4 | 8.69912E-06 | 6.96128E-10 | -2.04608E-14 | -2.23657E-18 | -2.9205E-31 | 9.35011E-06 | 3.18561E-10 | -7.71807E-15 | -1.82578E-18 | 1.12972E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 345.05 | mm | 4 | printed | f-theta coefficient, in text.md |
| h | height y of the light point on the drum | field 27 deg | 162.6 | mm | 1 | printed | half of the scanning width of 325.2 mm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The beam comes in at 40 degrees to the axis along the scan line, on one side. That is why the two
  halves of the faces differ. Positive y is the near side of the patent.
- Check over the scan of -27 to 27 degrees with a ray trace that includes all terms: along the scan
  line the focus is 9.7 mm in front of the drum to 1.5 mm behind it, across it 0.3 mm in front of
  the drum to 0.5 mm behind it. The beam lands 162.58 mm from the middle at the end of the line.
- The table was read by an AI from the text of the patent and traced before it was taken.
