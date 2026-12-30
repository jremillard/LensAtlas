# Folded eyepiece for a headset, 12.96 mm, half field 30 degrees

- lens: US11327274B2/example-3
- source: US11327274B2
- example: Numerical example 3, table 3 in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.96
- half_field_deg: 30.0
- wavelength_um: 0.5876
- reading: AI

## Description

A thin eyepiece by Canon for a head-mounted display. The light path is folded between a
half-transparent mirror and a reflecting polarizer. The stop is the pupil of the eye, 18 mm in front
of the lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.5.
- Half field: 30 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 18 | air | stop |
| 2 | sphere | infinity | 3 | 1.53110 / 55.9 |  |
| 3 | even asphere | -38.483 | 1.87 | air |  |
| 4 | sphere | -38.005 | -1.87 | mirror |  |
| 5 | even asphere | -38.483 | -3 | 1.53110 / 55.9 |  |
| 6 | sphere | infinity | 3 | mirror |  |
| 7 | even asphere | -38.483 | 1.87 | air |  |
| 8 | sphere | -38.005 | 1.83 | 1.63550 / 23.9 |  |
| 9 | even asphere | 99.896 | 1 | air |  |
| 10 | sphere | infinity | 3 | 1.48749 / 70.2 |  |
| 11 | sphere | -30.05 | 1 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.14783E-05 | 8.12048E-08 | -3.42503E-10 | 1.00372E-12 |
| 5 | 0 | 1.14783E-05 | 8.12048E-08 | -3.42503E-10 | 1.00372E-12 |
| 7 | 0 | 1.14783E-05 | 8.12048E-08 | -3.42503E-10 | 1.00372E-12 |
| 9 | 0 | -2.17485E-04 | 1.14074E-06 | -3.03928E-09 | 2.89322E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.96 | mm | 0.0518 | printed | Numerical example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first lens three times: it goes through, is reflected by the half-transparent
  surface 4, comes back, is reflected at surface 6 (the same face as surface 2, a reflecting
  polarizer) and leaves towards the display.
- The order is that of the patent: from the eye to the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
