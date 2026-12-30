# Laser scanning lens of one element, 136 mm, 220 mm line

- lens: US6137617A/example-4
- source: US6137617A
- example: Fourth Example, table 4 in text.md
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
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D1 y + D2 y² + D3 y³ + …). The
  radius cell has Rs, the value on the axis. The odd terms are the patent's BOC, BOD and BOE, the
  even ones BC to BF.
- Refractive index is at 788 nm, the wavelength of the laser.

## System

- Object at a distance of -364.7 from surface 1.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 2 mm
  for drawings.
- Half field: 46.342 degrees.
- Wavelengths: 0.788 um. The main one is 0.788 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.31 | air | stop, turning mirror (polygon) |
| 2 | toroid | y: 57.19, x: infinity | 11 | 1.51933 | asphere |
| 3 | toroid | y: 116.98, x: -14.98 | 113.69 | air | asphere |
| 4 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -9.60378E-06 | 5.16214E-09 | -1.53054E-12 | 2.04859E-16 |
| 3 | 0 | -6.3811E-06 | 2.1977E-09 | -3.7462E-13 | 9.847E-17 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D8 |
|---|---|---|---|---|---|---|---|
| 3 | -1.3981E-03 | 6.3712E-04 | 3.2889E-07 | -6.5701E-07 | -8.2191E-11 | 2.9711E-10 | -2.6051E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | beam at 46.342 deg | 110 | mm | 0.8 | printed | half of the scanning width Y_0 in table 4, text.md |
| h_half | height y of the light point on the drum | beam at 23.171 deg | 55 | mm | 0.6 | printed | even speed: fm times the angle, fm = 136 in table 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon). The light goes straight on here, without the fold,
  and the scan angle is the field angle. In truth the laser comes in at 60 degrees to the axis (from
  the side of positive y), the mirror face lies 12 mm from the center of the polygon, and at the
  middle of the scan the beam meets it 3.17 mm from the middle of the face, on the side away from
  the laser.
- The patent says that the beam can run together or apart on its way, but does not print how much.
  Without the lens it comes together 365 mm behind the turning mirror; this makes the middle of the
  line sharp. This is a virtual object, and its distance is negative.
- Across the scan line a cylinder lens in front of the mirror, not described in numbers, focuses the
  beam on the mirror face.
- Check with the turning polygon traced as described above, over the whole scan: the light point
  lands within 0.32 mm of its place, the focus along the line stays within 0.0 and 1.3 mm of the
  drum, and across it within 0.1 and 1.0 mm. That proves the table with all odd terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
