# Laser scanning lens, 2 elements, 345 mm, half field 27 degrees

- lens: US6512623B1/embodiment-2
- source: US6512623B1
- example: Embodiment 2, Tables 3 and 4, in text.md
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
  curve along the scan line. The radius cell has Rs, the value on the axis.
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
| 1 | toroid | y: -328.213, x: infinity | 13.05 | 1.52757 |  |
| 2 | toroid | y: -119.838, x: infinity | 180 | air |  |
| 3 | toroid | y: -298.943, x: -1555150 | 10 | 1.52757 |  |
| 4 | toroid | y: -278.835, x: -55.826 | 168.23 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 6.64507 | 2.13402E-09 | 2.0477E-12 | -1.67237E-17 |
| 2 | -0.635104 | -3.84218E-08 | -4.37587E-13 | 0 |
| 3 | -0.604406 | -1.86149E-08 | -4.86392E-14 | 0 |
| 4 | 1.36517 | -2.08809E-08 | 3.11491E-15 | 0 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 |
|---|---|---|---|---|
| 3 | 1997.83 | 20.88 | 0 | 0 |
| 4 | 9.14182E-06 | 2.07961E-10 | 3.3032E-15 | -1.12887E-21 |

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
- The real beam leaves the mirror face at 2 degrees across the scan line. The table and the check
  have it on the axis: a beam at that angle would meet the last lens far from its axis and be sharp
  17 to 48 mm in front of the drum across the line. The patent does not say how the lenses are set
  for the slant.
- Check over the scan of -27 to 27 degrees with a ray trace that includes all terms: along the scan
  line the focus is 0.0 to 0.4 mm in front of the drum, across it 0.2 mm in front of the drum to 0.1
  mm behind it. The beam lands 162.68 mm from the middle at the end of the line.
- The last space is printed 16.82 mm. It is taken as 168.23, the number of the fourth embodiment:
  the light is then sharp on the drum in both directions, and the line has its printed length.
- The table was read by an AI from the text of the patent and traced before it was taken.
