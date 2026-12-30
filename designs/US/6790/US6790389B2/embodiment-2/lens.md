# Laser scanning lens, 3 elements, 200 mm

- lens: US6790389B2/embodiment-2
- source: US6790389B2
- example: Second embodiment, Tables 4 to 6, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 30.9
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Pentax, made of three lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + B4 Y⁴ + B6 Y⁶,
  with r the radius in the radius cell. It is measured in the plane parallel to the axis. The
  formula is lost in the text; this reading keeps the focus across the scan line within 1.4 mm of
  the drum over the whole scan.

## System

- Object at infinity.
- Stop: 46.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 30.9 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -75, x: 1000 | 5 | 1.48617 | asphere |
| 2 | toroid | y: -69.1, x: -400.7 | 2 | air | asphere |
| 3 | sphere | infinity | 10 | 1.51072 |  |
| 4 | toroid | y: -115.8, x: infinity | 106.5 | air |  |
| 5 | toroid | y: -722.7, x: 29.71 | 4 | 1.48617 | asphere |
| 6 | even asphere | -1750.8 | 90 | air | asphere |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.93E-06 | 2.35E-10 | 0 |
| 2 | 0 | 2.56E-06 | 3.83E-10 | 0 |
| 5 | 0 | 5.39E-08 | -3.29E-12 | 6.43E-18 |
| 6 | 0 | -3.82E-08 | 3.35E-12 | -3.09E-16 |

Change of the curvature across the scan line:

| surface | B1 | B2 | B4 |
|---|---|---|---|
| 5 | -1.18E-06 | -9.25E-07 | 2.3E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.8 | printed | data of Second embodiment, Tables 4 to 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- In front of the turning mirror stands a cylinder lens that is not in the table: radius 50.00 mm
  across the scan line, 4.00 mm thick, index 1.51072, 97.00 mm from the mirror.
- Check of the scan: at 10.3, 20.6 and 30.9 degrees the beam lands at 35.9, 71.9 and 107.9 mm; the
  focal length times the angle gives 36.0, 71.9 and 107.9 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.6: the
  image lies 90.6 mm behind the lens, the drum 90.0 mm.
- Check over the whole scan up to 30.9 degrees on both sides: along the scan line the focus stays
  within 0.3 mm of the drum. Across it the focus lies between -0.0 and +0.8 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 0.60 and 0.61.
- The table was read by an AI from the text of the patent and traced before it was taken.
