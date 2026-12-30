# Laser scanning lens, 3 elements, 218.19 mm

- lens: US5442477A/embodiment-4
- source: US5442477A
- example: Embodiment 4, Table 7, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 218.19
- half_field_deg: 28.13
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
- Stop: 65 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 28.13 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -166.501 | 5 | 1.48617 | asphere |
| 2 | even asphere | -166.421 | 4 | air | asphere |
| 3 | sphere | infinity | 13 | 1.63552 |  |
| 4 | sphere | -138.695 | 137 | air |  |
| 5 | toroid | y: -1257.266, x: 30.874 | 5 | 1.48617 |  |
| 6 | sphere | -2435.268 | 77.78 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 3.7717 | 5.22427E-08 | 1.04766E-11 | 8.74634E-16 |
| 2 | -0.0628 | 1.95905E-09 | 3.17456E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 218.19 | mm | 0.873 | printed | data of Embodiment 4, Table 7, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 77.78 | mm | 0.311 | printed | data of Embodiment 4, Table 7, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent says that the radius across the scan line grows toward the ends of that lens. It prints
  only the value in the middle.
- Check of the scan: at 9.38, 18.75 and 28.13 degrees the beam lands at 35.8, 71.8 and 108.2 mm; the
  focal length times the angle gives 35.7, 71.4 and 107.1 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.495:
  the image lies 78.6 mm behind the lens, the drum 77.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
