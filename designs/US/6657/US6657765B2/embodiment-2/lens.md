# Laser scanning lens, 2 elements

- lens: US6657765B2/embodiment-2
- source: US6657765B2
- example: Second embodiment, Table 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.665
- reading: AI

## Description

The two scanning lenses of a small laser scanner, by Ricoh. A tiny swinging mirror turns the light;
the light bounces five times between it and a fixed mirror, so that a swing of 3.7 degrees turns the
light by up to 35 degrees. The lenses focus the light on the drum and make the spot move evenly. The
table runs from the last bounce on the swinging mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 665 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + …, with r the
  radius in the radius cell. It is measured in the plane parallel to the axis.

## System

- Object at infinity.
- Stop: 10.4 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: image heights up to 25.7.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 296.55, x: -11.1 | 6.417 | 1.52677 | asphere |
| 2 | toroid | y: -26.86, x: -35.2 | 11.74 | air | asphere |
| 3 | toroid | y: 75.84, x: -12.95 | 2.56 | 1.52677 | asphere |
| 4 | toroid | y: 151.23, x: -5.12 | 29.3 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 185 | 2.08E-06 | -2.905E-09 | -1.15E-11 | 2.196E-14 | 0 | 0 |
| 2 | -0.193 | 2.91E-06 | 1.375E-09 | -5.348E-12 | 2.535E-14 | 0 | 0 |
| 3 | -13.9 | -1.102E-06 | -9.881E-10 | 1.072E-12 | 2.258E-15 | -1.035E-18 | -1.427E-23 |
| 4 | -69.1 | -2.188E-06 | 4.3228E-10 | 2.7814E-12 | -1.214E-15 | 7.686E-19 | 4.073E-22 |

Change of the curvature across the scan line:

| surface | B2 | B4 | B6 | B8 | B10 | B12 |
|---|---|---|---|---|---|---|
| 1 | 3.95E-04 | -9.533E-07 | 1.906E-09 | 1.57E-10 | -3.37E-13 | 4.326E-15 |
| 2 | -3.253E-04 | 2.14E-07 | 5.939E-09 | 2.108E-11 | 1.117E-13 | 1.201E-15 |
| 3 | -5.281E-06 | 1.462E-08 | -3.916E-11 | 3.006E-13 | 5.198E-16 | 4.551E-18 |
| 4 | 8.18E-05 | -1.48E-07 | 1.26E-10 | 7E-14 | 0 | 4.5E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 29.3 | mm | 0.4 | printed | Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the place of the last bounce on the swinging mirror. The light goes straight on here,
  without the fold, and the scan angle is the field angle.
- The patent moves the first lens by 0.3 mm and the second by 1.1 mm across the scan line and tilts
  both a little, without giving the tilt. This is left out here.
- The middle line of the first and the last lens surface is bent across the scan line: Z0(Y) = d2 Y²
  + d4 Y⁴ + d6 Y⁶ with d2 = 2.0E-04, d4 = 3.08E-06, d6 = 2.3E-08 for surface 1 and d2 = -4.0E-05, d4
  = -5.0E-09, d6 = 4.38E-11 for surface 4. This bend is not in the table here; it does not change
  the focus along the scan line.
- Traced through the whole system up to 35 degrees on both sides (spot at 25.6 mm): along the scan
  line the focus stays within 0.7 mm of the drum. Across it the focus lies between +1.3 and +1.9 mm
  from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 0.77 and 0.88. The scan line is straight to
  0.00 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
