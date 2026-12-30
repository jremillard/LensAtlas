# Laser scanning lens for two beams, 2 elements

- lens: US6198562B1/example-1
- source: US6198562B1
- example: Example 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 37.9
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for a laser printer or digital copier, by Ricoh, that draws two lines at once. The
two beams meet on the turning mirror at a small angle. The second lens has a different radius across
the scan line at every place; it images the facet of the mirror onto the drum. The table runs from
the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at the wavelength of the laser, which the patent does not print.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K and the terms of surfaces 2, 3 and 4 hold for the curve along the scan line (y).
- The radius across the scan line changes along it: r_x(y) = r_x + a1 y + a2 y² + a3 y³ + …

## System

- Object at a distance of -1814.4 from surface 1.
- Stop: 45.6 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 37.9 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -174.41 | 22 | 1.52706 | element 1, asphere |
| 2 | toroid | y: -58.8, x: infinity | 51.5 | air | asphere |
| 3 | toroid | y: -341.72, x: -37.25 | 3.5 | 1.52706 | element 2, asphere |
| 4 | toroid | y: -680.32, x: -16.62 | 106.9 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.3 | 1.41E-08 | -3.06E-11 | -2.7E-13 | 4.737E-17 | 6.56E-21 |
| 2 | -0.113 | 4.977E-07 | -5.799E-11 | 1.392E-14 | -4.327E-17 | 0 |
| 3 | -88.49 | -1.093E-07 | -1.154E-11 | -1.387E-15 | 2.57E-19 | 0 |
| 4 | -79.39 | -2.376E-07 | -8.612E-12 | -1.278E-16 | 1.268E-21 | 0 |

Change of the radius across the scan line:

| surface | a1 | a2 | a3 | a4 | a5 | a6 | a7 | a8 | a9 | a10 | a11 | a12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.868E-03 | 1.312E-06 | -9.056E-07 | -2.529E-10 | 1.309E-11 | -1.833E-13 | 2.564E-14 | 2.986E-17 | -7.083E-18 | 1.541E-21 | 5.928E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification across the scan line (x) | object at the turning mirror | -0.84 |  | 0.01 | printed | Example 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field of 37.9 degrees is calculated from the printed image height of about 108 mm: the
  beam moves 2.85 mm for each degree.
- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The beam runs together weakly: without the lenses it would come to a point 1860 mm behind the
  mirror along the scan line. Across the scan line it has a line focus on the mirror.
- Check with real rays: the beam lands at 0.0, 42.7, 85.4, 119.6 mm for 0, 15, 30 and 42 degrees;
  the focus stays within 1.6 mm along the scan line and 2.1 mm across it.
- The lenses are shifted by 0.7 to 0.8 mm along the scan line and tilted a little, to balance the
  turning mirror, whose face moves. That is left out here.
- Example 2 is a single lens. It is left out: with the printed terms the beam across the scan line
  is out of focus by up to 100 mm at the end of the line, and no single misprint explains it. Along
  the scan line all is well if K of its second surface is +4.7 instead of -4.7.
- The table was read by an AI from the text of the patent and traced before it was taken.
