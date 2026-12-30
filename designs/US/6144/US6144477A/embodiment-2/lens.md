# Laser scanning lens, 3 elements, 179.4 mm

- lens: US6144477A/embodiment-2
- source: US6144477A
- example: Embodiment 2, Table 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.4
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
- Stop: 32 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 34.4 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -104.78 | 6.5 | 1.486 |  |
| 2 | sphere | -46.96 | 2 | air |  |
| 3 | sphere | -72.4 | 4 | 1.486 |  |
| 4 | even asphere | -71.63 | 105.26 | air | asphere |
| 5 | toroid | y: -389.13, x: 23.18 | 4 | 1.486 | asphere |
| 6 | sphere | -4762.16 | 65.2 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 2.66E-07 | -1.759E-11 | 0 |
| 5 | 0 | 1.687E-07 | -6.575E-12 | 1.948E-16 |

Change of the curvature across the scan line:

| surface | D1 | D2 | D4 | D6 |
|---|---|---|---|---|
| 5 | -0.7521e-09 | -0.1539e-05 | 0.5063e-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 179.4 | mm | 0.718 | printed | data of Embodiment 2, Table 2, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 65.2 | mm | 0.261 | printed | data of Embodiment 2, Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The changing curvature keeps the focus across the scan line on the drum along the whole scan.
- Check of the scan: at 11.47, 22.93 and 34.4 degrees the beam lands at 36.0, 72.1 and 108.1 mm; the
  focal length times the angle gives 35.9, 71.8 and 107.7 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.563:
  the image lies 64.7 mm behind the lens, the drum 65.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
