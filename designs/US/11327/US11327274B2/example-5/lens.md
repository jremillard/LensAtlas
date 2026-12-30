# Folded eyepiece for a headset, 15.06 mm, half field 35 degrees

- lens: US11327274B2/example-5
- source: US11327274B2
- example: Numerical example 5, table 5 in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.06
- half_field_deg: 35.0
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
- Half field: 35 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 18 | air | stop |
| 2 | sphere | -90.909 | 4 | 1.48749 / 70.2 |  |
| 3 | sphere | -35.422 | 1.5 | air |  |
| 4 | even asphere | -31.957 | -1.5 | mirror |  |
| 5 | sphere | -35.422 | -4 | 1.48749 / 70.2 |  |
| 6 | sphere | -90.909 | 4 | mirror |  |
| 7 | sphere | -35.422 | 1.5 | air |  |
| 8 | even asphere | -31.957 | 2.62 | 1.63550 / 23.9 |  |
| 9 | even asphere | -41.393 | 1 | air |  |
| 10 | sphere | infinity | 4 | 1.51633 / 64.1 |  |
| 11 | sphere | -30.563 | 1 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.25436E-06 | 2.13936E-08 | -7.97923E-11 | 2.57813E-13 |
| 8 | 0 | -1.25436E-06 | 2.13936E-08 | -7.97923E-11 | 2.57813E-13 |
| 9 | 0 | 8.53555E-05 | -9.90936E-07 | 4.17264E-09 | -6.36954E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.06 | mm | 0.0602 | printed | Numerical example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first lens three times: it goes through, is reflected by the half-transparent
  surface 4, comes back, is reflected at surface 6 (the same face as surface 2, a reflecting
  polarizer) and leaves towards the display.
- The order is that of the patent: from the eye to the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
