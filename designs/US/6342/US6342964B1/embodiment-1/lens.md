# Laser scanning lens with a diffractive cover plate, 4 elements, 300 mm line

- lens: US6342964B1/embodiment-1
- source: US6342964B1
- example: First embodiment, tables 1 to 4 in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, even asphere, diffractive, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 43
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer with several beams, by Asahi Kogaku (Pentax). The lasers differ
a little in color, and an ordinary lens would write lines of different length. A thin plate in front
of the turning mirror, which also is its cover glass, has fine steps on one face that cancel this.
The last lens is long and narrow and works almost only across the scan line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- The curvature across the scan line changes along it: 1/r(y) = 1/r + B1 y + B2 y² + B3 y³ + ….
- Diffractive surface: the table C2 C4 … gives the added path difference in mm, C2 r² + C4 r⁴ + …,
  at 780 nm in the first order. A negative C2 brings light together.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 43 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | stop, turning mirror (polygon) |
| 2 | even asphere | -1403.95 | 2 | 1.48617 | element 1, asphere |
| 3 | even asphere | 940.67 | 33.5 | air | diffractive, asphere |
| 4 | even asphere | -175.567 | 7 | 1.48617 | element 2, asphere |
| 5 | even asphere | -116.265 | 2 | air | asphere |
| 6 | sphere | infinity | 15 | 1.76591 | element 3 |
| 7 | sphere | -212.49 | 115 | air |  |
| 8 | toroid | y: -1712.51, x: 29.348 | 5 | 1.48617 | element 4, asphere |
| 9 | sphere | -3498 | 79.5 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.926E-06 | 1.463E-09 | 0 |
| 3 | 0 | -1.118E-06 | -1.422E-09 | 2.538E-12 |
| 4 | 2.8 | -7.488E-07 | 3.283E-10 | -2.57E-15 |
| 5 | 0.8 | -5.112E-07 | 1.319E-10 | 3.76E-14 |
| 8 | 0 | 1.264E-08 | 4.22E-13 | -3E-17 |

Change of the curvature across the scan line:

| surface | B1 | B2 | B4 | B6 | B8 |
|---|---|---|---|---|---|
| 8 | -1.894E-06 | -5.892E-07 | -1.114E-12 | 1.25E-15 | -3.484E-20 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -4.344249E-04 | -2.929103E-07 | 9.59868E-10 | -1.216168E-13 | -1.19613E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.8 | printed | table 1 |
| h | height of the chief ray on the drum along the scan line | beam at 43 deg | 150 | mm | 0.6 | printed | scan width of 300 mm in table 1 |
| f_doe | focal length of the diffractive steps alone |  | 1150.95 | mm | 5 | printed | text above table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the arrangement of figure 4A of the patent, with the plate straight. The same plate is
  also used tilted by 10 degrees along the scan line and shifted by 2.5 mm (figure 4C), so that the
  beam on its way to the mirror passes it as well. That only changes how well the colors meet.
- The first row is the turning mirror. The light goes straight on here, without the fold, and the
  scan angle is the field angle.
- Left out: a cylinder lens 94.5 mm in front of the mirror, index 1.51072, 4 mm thick, radius of 50
  mm across the scan line and flat along it, then flat. It makes a line of light on the mirror, so
  that a tilted facet does no harm.
- The patent prints the path difference in wavelengths; C is that number times 0.00078 mm.
- Check with real rays from -43 to 43 degrees: the spot lands within 0.1 mm of the focal length
  times the angle, and the focus stays within 0.8 mm of the drum along the scan line and within 1.7
  mm across it. This proves all the terms.
- The second and fourth embodiments change only the plate, but two of their tables are missing in
  the text. In the third the printed terms do not lead the light to its place; it was left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
