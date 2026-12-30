# Laser scanning lens, 2 elements

- lens: US6633423B2/embodiment-1
- source: US6633423B2
- example: Embodiment 1, table 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, for a mirror wheel that is smaller than the beam. One
plastic lens focuses the light along the scan line; a long, thin lens near the middle of the path
images the mirror facet onto the drum. A diffraction grating that keeps the focus in place when the
printer warms up stands between the laser and the mirror, so it is not in this table.  The table
runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r_x(y) = r_x (1 + D2 y² + D4 y⁴).

## System

- Object at infinity.
- Stop: 89.22 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 27 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 375.683, x: infinity | 11.63 | 1.5242 | element 1, asphere |
| 2 | toroid | y: -343.863, x: infinity | 198 | air | asphere |
| 3 | toroid | y: -1000, x: -142.976 | 4 | 1.5242 | element 2, shifted 8 mm across the scan line |
| 4 | toroid | y: -1000, x: -37.357 | 140.22 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.993 | -4.492E-09 | -1.18E-10 | 7.172E-15 | 7.873E-19 |
| 2 | -39.76 | -6.796E-08 | -7.408E-11 | -6.572E-15 | 1.461E-18 |

Change of the radius across the scan line:

| surface | D2 | D4 |
|---|---|---|
| 4 | 6e-06 | -2.899e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface | along the scan line (y) | 140.22 | mm | 3 | printed | table 1, the drum |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check with real rays: with parallel light on the mirror the beam lands at 48.2, 96.4, 144.6 mm for
  8, 16 and 24 degrees. The focus along the scan line stays within 4 mm of the drum and across it
  (with the light starting as a line on the mirror) within 1.4 mm.
- In the patent the light meets the mirror 2 degrees out of the plane of the scan, and the long lens
  is moved by 8.00 mm across the scan line so that the slanted beam passes through its middle. The
  table here has the lenses in one line, without both.
- The patent also prints the lenses between the laser and the mirror (a collimator and a cylinder
  lens). They are not in this table.
- The table was read by an AI from the text of the patent and traced before it was taken.
