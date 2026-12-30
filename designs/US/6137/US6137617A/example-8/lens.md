# Laser scanning lens of one element, 136 mm, 220 mm line

- lens: US6137617A/example-8
- source: US6137617A
- example: Eighth Example, table 10 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid, sphere
- materials: refractive index
- configurations: 1
- object: finite
- half_field_deg: 46.342
- wavelength_um: 0.788
- reading: AI

## Description

A single plastic lens for a laser printer, by Matsushita. It focuses the beam from a turning polygon
mirror and makes the light point run at an even speed along a line of 220 mm. The laser comes in
from the side, so the point where the mirror throws it back wanders during the turn. The patent
moves the mirror a little and gives the lens a back face with unequal halves to make up for it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The odd terms A3 to A9 of surface 3 count with the sign of y.
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D1 y + D2 y² + D3 y³ + …). The
  radius cell has Rs, the value on the axis. The odd terms are the patent's BOC, BOD and BOE, the
  even ones BC to BF.
- Refractive index is at 788 nm, the wavelength of the laser.

## System

- Object at a distance of 1195.2 from surface 1.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 2 mm
  for drawings.
- Half field: 46.342 degrees.
- Wavelengths: 0.788 um. The main one is 0.788 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.01 | air | stop, turning mirror (polygon) |
| 2 | toroid | y: 130, x: infinity | 13 | 1.51933 | asphere |
| 3 | toroid | y: -125.19, x: -14.32 | 134.94 | air | asphere |
| 4 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -7.22467E-06 | 0 | 8.33401E-09 | 0 | -6.341E-12 | 0 | 1.66073E-15 |
| 3 | 0 | 7.7955E-07 | -3.1223E-06 | -2.1624E-09 | 1.7261E-10 | 1.0574E-12 | 1.515E-12 | -1.4429E-16 | -1.2978E-15 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D8 |
|---|---|---|---|---|---|---|---|
| 3 | -7.8694E-04 | 2.6983E-04 | -4.5514E-07 | -4.6558E-07 | 3.6077E-10 | 4.6877E-10 | -2.7974E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | beam at 46.342 deg | 110 | mm | 0.8 | printed | half of the scanning width Y_0 in table 10, text.md |
| h_half | height y of the light point on the drum | beam at 23.171 deg | 55 | mm | 0.6 | printed | even speed: fm times the angle, fm = 136 in table 10, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon). The light goes straight on here, without the fold,
  and the scan angle is the field angle. In truth the laser comes in at 60 degrees to the axis (from
  the side of positive y), the mirror face lies 17.32 mm from the center of the polygon, and at the
  middle of the scan the beam meets it 1.35 mm from the middle of the face, on the side away from
  the laser.
- The patent says that the beam can run together or apart on its way, but does not print how much.
  Without the lens it comes together 1195 mm in front of the turning mirror; this makes the middle
  of the line sharp.
- Across the scan line a cylinder lens in front of the mirror, not described in numbers, focuses the
  beam on the mirror face.
- Check with the turning polygon traced as described above, over the whole scan: the light point
  lands within 0.25 mm of its place, the focus along the line stays within -0.6 and 1.5 mm of the
  drum, and across it within 1.2 and 1.5 mm. That proves the table with all odd terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
