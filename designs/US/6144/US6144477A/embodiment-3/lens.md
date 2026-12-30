# Laser scanning lens, 3 elements, 179.6 mm

- lens: US6144477A/embodiment-3
- source: US6144477A
- example: Embodiment 3, Table 3, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.6
- half_field_deg: 34.4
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
- Stop: 20 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 34.4 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -53.65 | 4 | 1.486 |  |
| 2 | sphere | -37.46 | 2 | air |  |
| 3 | sphere | -54.2 | 3 | 1.486 |  |
| 4 | even asphere | -45.93 | 108.6 | air | asphere |
| 5 | toroid | y: -391.29, x: 22.32 | 4 | 1.486 | asphere |
| 6 | sphere | -2902.29 | 65.2 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 4.712E-07 | -4.228E-10 | 0 |
| 5 | 0 | 2.137E-07 | -1.164E-11 | 3.854E-16 |

Change of the curvature across the scan line:

| surface | D1 | D2 | D4 | D6 |
|---|---|---|---|---|
| 5 | 0.4385e-07 | -0.1963e-05 | 0.7358e-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 179.6 | mm | 0.718 | printed | data of Embodiment 3, Table 3, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 65.2 | mm | 0.261 | printed | data of Embodiment 3, Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The changing curvature keeps the focus across the scan line on the drum along the whole scan.
- A8 of surface 5 is printed 0.3854e-14. With it the picture bends away by 40 mm at the end of the
  scan. With 0.3854e-15 it is flat within 1 mm and the beam lands in the right place, so the printed
  power of ten is a misprint.
- Check of the scan: at 11.47, 22.93 and 34.4 degrees the beam lands at 36.0, 72.1 and 108.2 mm; the
  focal length times the angle gives 36.0, 71.9 and 107.8 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.58: the
  image lies 64.5 mm behind the lens, the drum 65.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
