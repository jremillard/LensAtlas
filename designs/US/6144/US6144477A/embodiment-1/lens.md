# Laser scanning lens, 3 elements, 144.9 mm

- lens: US6144477A/embodiment-1
- source: US6144477A
- example: Embodiment 1, Table 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 144.9
- half_field_deg: 42.7
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of three lenses. Toric surfaces
give it a different power across the scan line: there it images the mirror facet onto the drum, so
that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- The refractive index is that at 780 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: C(y) = 1/Rz + D1 y + D2 y² + D4 y⁴ + D6 y⁶,
  with y along the scan line. The patent numbers the terms AS1 to AS6.

## System

- Object at infinity.
- Stop: 32 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 42.7 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -190.08 | 11 | 1.486 |  |
| 2 | sphere | -48.33 | 2 | air |  |
| 3 | sphere | -101.63 | 3 | 1.486 |  |
| 4 | even asphere | -105.82 | 83.27 | air | asphere |
| 5 | toroid | y: -252.82, x: 19.45 | 4 | 1.486 | asphere |
| 6 | sphere | -1177.36 | 51.7 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 4.673E-07 | -1.459E-10 | 4.559E-14 |
| 5 | 0 | 3.278E-07 | -2.661E-11 | 1.296E-15 |

Change of the curvature across the scan line:

| surface | D1 | D2 | D4 | D6 |
|---|---|---|---|---|
| 5 | -0.8476e-06 | -0.2326e-05 | 0.6048e-10 | 0.4349e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 144.9 | mm | 0.58 | printed | data of Embodiment 1, Table 1, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 51.7 | mm | 0.207 | printed | data of Embodiment 1, Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- At the end of the scan the focus across the scan line lies 16 mm in front of the drum as the table
  is printed; up to 28 degrees it is within 2 mm.
- Check of the scan: at 14.23, 28.47 and 42.7 degrees the beam lands at 36.0, 71.9 and 107.8 mm; the
  focal length times the angle gives 36.0, 72.0 and 108.0 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.54: the
  image lies 51.2 mm behind the lens, the drum 51.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
