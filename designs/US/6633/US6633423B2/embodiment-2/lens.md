# Laser scanning lens, 2 elements, one diffractive

- lens: US6633423B2/embodiment-2
- source: US6633423B2
- example: Embodiment 2, table 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, for a mirror wheel that is smaller than the beam. One
plastic lens focuses the light along the scan line; a long, thin lens near the middle of the path
images the mirror facet onto the drum. The second face of the first lens carries a diffraction
grating that keeps the focus in place when the printer warms up.  The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r_x(y) = r_x (1 + D2 y² + D4 y⁴).
- Diffractive surface: it adds the light path in mm that the last table gives, the sum of its
  numbers times y^n, in the first order at 780 nm. A negative number at y² brings light together.

## System

- Object at infinity.
- Stop: 90.03 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 27 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 404.15, x: infinity | 8.77 | 1.5242 | element 1, diffractive, asphere |
| 2 | toroid | y: -953.301, x: infinity | 198 | air | asphere |
| 3 | toroid | y: -1000, x: -142.976 | 4 | 1.5242 | element 2, shifted 8 mm across the scan line |
| 4 | toroid | y: -1000, x: -37.219 | 139.43 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.765 | -1.791E-08 | -1.304E-10 | 7.001E-15 | 1.236E-18 |
| 2 | -47.38 | -6.863E-08 | -7.504E-11 | -3.531E-15 | 1.063E-18 |

Change of the radius across the scan line:

| surface | D2 | D4 |
|---|---|---|
| 4 | 6.019e-06 | -2.899e-11 |

Diffractive terms of surface 1, in mm of light path at 0.78 µm:

| term | surface 1 |
|---|---|
| x^0 y^2 | -0.0005315 |
| x^0 y^4 | 6.257e-08 |
| x^0 y^6 | -2.579e-11 |
| x^0 y^8 | 2.452e-15 |
| x^0 y^10 | 2.189e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface | along the scan line (y) | 139.43 | mm | 3 | printed | table 2, the drum |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffraction grating is on the face that looks at the turning mirror, as the text says. There
  the parallel light comes together 0.2 mm from the printed drum; on the other face it would miss it
  by 3 mm, and by 24 mm at 27 degrees.
- Check with real rays: with parallel light on the mirror the beam lands at 48.2, 96.4, 144.6 mm for
  8, 16 and 24 degrees. The focus along the scan line stays within 6 mm of the drum up to 27
  degrees.
- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- In the patent the light meets the mirror 2 degrees out of the plane of the scan, and the long lens
  is moved by 8.00 mm across the scan line so that the slanted beam passes through its middle. The
  table here has the lenses in one line, without both.
- The patent also prints the lenses between the laser and the mirror (a collimator and a cylinder
  lens). They are not in this table.
- The number of y⁴ of the grating (C14) is printed 6.257E+08. This must be 6.257E-08; with it the
  scan comes out right.
- The table was read by an AI from the text of the patent and traced before it was taken.
