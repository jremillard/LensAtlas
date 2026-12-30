# Laser scanner with one curved mirror and one long lens, K = 135.5 mm

- lens: US5973813A/embodiment-8
- source: US5973813A
- example: Embodiment 8 in text.md
- type: laser scanning lens, folded
- elements: 1
- surfaces: sphere, even asphere, toroid, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

A scanning system for a laser printer by Asahi Optical (Pentax). A curved mirror does almost all the
focusing along the scan line and spreads the beam evenly over it; one long plastic lens near the
drum focuses across the line and images the facet of the polygon onto the drum. From the patent
"Reflection type optical scanning system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- y is along the scan line, x across it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about y turns the z axis
  towards +x. Its thickness follows the new z axis. After the mirror the axes are turned with the
  light, so all thicknesses are positive.
- The material after the mirror is air.
- Toroid, surface 6: the asphere of the table with r = y, turned about an axis parallel to y at the
  distance of the x radius from the vertex.
- Toroid, surface 2: along the scan line the asphere of the table with r = y. Across it a circle
  with the curvature 1/(x radius) + AS1 y + AS2 y² + AS4 y⁴.

## System

- Object at infinity. That is along the scan line (y). Across it (x) the object is a line on the
  turning mirror.
- Stop: 59.8 in front of surface 1. It is the turning mirror.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees. This is the scan angle to each side.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | toroid | y: -261.5, x: 168.4 | 0 | mirror | asphere |
| 3 | coordinate break |  | 70.8 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | infinity | 6.5 | 1.48617 | element 1, asphere |
| 6 | toroid | y: 737, x: -18.4 | 58 | air | asphere |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 2 | -11 | -1.8E-05 | -2.16E-08 | 0 |
| 5 | 0 | 0 | 7E-08 | -1.1E-12 |
| 6 | 10.9 | 0 | -4.84E-08 | 2.1E-12 |

Curvature across the scan line along the surface:

| surface | AS2 | AS4 |
|---|---|---|
| 2 | -5.8E-07 | -5.8E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | -8 | 0 | decenter first |
| 3 | 0 | 0 | 0 | 172 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| curvature_change | change of the curvature of the mirror across the scan line, from the middle to the end of the scan, divided by the scan angle in degrees | scan angle 42.97 degrees | -3.8E-05 | 1/mm/deg | 3E-06 | printed | Table 8 in text.md, (Ce-Cc)/W |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light comes from the turning mirror (polygon), 59.8 in front of surface 1. The axis at the
  start is the ray in the middle of the scan. The beam meets the facet 6 degrees out of the plane
  across the axis of the polygon, so the turned beams lie on a flat cone: at the scan angle w the
  direction is (x, y, z) = (sin a, cos a sin w, cos a cos w), turned about y by a = 6 degrees so
  that w = 0 runs along z.
- The curved mirror is tilted by 8 degrees across the scan line, so the light passes the polygon on
  its way back. The patent does not say how the signs of its two angles and of the shift belong
  together. Of all choices only this one gives a straight scan line and an even focus across it, and
  it does so in all nine embodiments.
- Check with rays in space at scan angles of 0, 15, 30 and 45 degrees: the focus along the scan line
  lies 57.7, 57.9, 58.1, 59.3 mm behind the last lens face, the one across it 57.7, 57.8, 57.8, 57.6
  mm. The place on the drum divided by the angle is 135.4, 135.7, 135.6 mm per radian. The heights
  across the line differ by 0.09 mm.
- The patent does not print the distance to the drum. 58 is the mean place of the focus in these
  rays.
- In front of the polygon the patent has a cylindrical lens (index 1.48617, thickness 2, radius
  55.42 across the scan line on its front face, 113 in front of the polygon). It is not part of the
  prescription here.
- The patent prints K = 200.0 and W = 42.97 degrees, the numbers of Embodiment 3. The table gives
  135.5, the number of the other embodiments, so these two are probably misprints. They are not
  compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
