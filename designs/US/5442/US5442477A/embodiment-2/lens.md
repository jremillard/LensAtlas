# Laser scanning lens, 3 elements, 210.48 mm

- lens: US5442477A/embodiment-2
- source: US5442477A
- example: Embodiment 2, Table 3, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 210.48
- half_field_deg: 29.47
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of three lenses. Toric surfaces
give it a different power across the scan line: there it images the mirror facet onto the drum, so
that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- The refractive index is that at 780 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 55 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 29.47 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -153.5 | 4 | 1.48617 | asphere |
| 2 | sphere | -163.4 | 2.2 | air |  |
| 3 | sphere | infinity | 15.5 | 1.51072 |  |
| 4 | sphere | -105.8 | 130.8 | air |  |
| 5 | toroid | y: -788, x: 31.38 | 6.5 | 1.48617 |  |
| 6 | even asphere | -645 | 78.81 | air | asphere |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 3.546 | -8.376E-09 | 2.558E-11 | 3.55E-15 |
| 6 | -2.11 | -3.497E-08 | 1.029E-12 | 5.225E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 210.48 | mm | 0.842 | printed | data of Embodiment 2, Table 3, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 78.81 | mm | 0.315 | printed | data of Embodiment 2, Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent says that the radius across the scan line grows toward the ends of that lens. It prints
  only the value in the middle.
- Check of the scan: at 9.82, 19.65 and 29.47 degrees the beam lands at 36.1, 72.1 and 108.5 mm; the
  focal length times the angle gives 36.1, 72.2 and 108.3 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.531:
  the image lies 79.2 mm behind the lens, the drum 78.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
