# Lens that makes a laser line for a scanner, 10 mm

- lens: US6275318B1/embodiment-4
- source: US6275318B1
- example: Fourth embodiment, Table 4, in text.md
- type: laser scanning lens, collimator
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- wavelength_um: 0.78
- reading: AI

## Description

A single plastic or glass lens in front of a laser diode, by Asahi Optical (Pentax). It does the
work of the collimator and of the cylindrical lens of a laser printer: along the scan line the light
leaves parallel, across it the light runs together to a line on the turning mirror, 100 mm away. The
table runs against the light, from the line to the laser diode.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- y is along the scan line, x across it. The patent calls the direction across z.
- The face of a surface with a line in the second table is the asphere along y. Across it the face
  is a circle with the radius r_x(y) = 1 / (1/r_x + B1 y + B2 y² + ...), with r_x the second radius
  in the table.

## System

- Object at infinity. That is along the scan line (y). Across it (x) the object is a line, 100 in
  front of surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/5 for drawings.
- Field: not given in the text.
- Image plane: the laser diode at the printed distance, the last thickness. 0.25 of it is the cover
  glass of the laser.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 7.18, x: 6.42 | 5.5 | 1.68821 | asphere |
| 2 | toroid | y: -114.05, x: -217.48 | 6.96 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.381 | -8.08E-05 | -1.39E-06 | -1.48E-08 |

Curvature across the scan line along the lens:

| surface | B2 | B4 | B6 |
|---|---|---|---|
| 1 | 3.13E-4 | 7.14E-5 | -5.75E-6 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 10 | mm | 0.04 | printed | Table 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index and thickness of the cover glass of the laser are not in the table. The last thickness
  is the whole printed distance to the laser, as air. The paraxial image lies 0.083 mm closer, the
  same along and across the scan line: a plate of 0.25 mm and index 1.5 shifts it by that much.
- The patent prints a magnification of -0.07 across the scan line. The table gives -0.101 with the
  line 100 mm in front of surface 1, and the same focus as along the scan line, so the printed
  number does not belong to these tables. It is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
