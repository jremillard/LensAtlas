# Laser scanning lens, 2 elements, 270 mm

- lens: US6104520A/example-1
- source: US6104520A
- example: Numerical example 1, Table 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 270
- half_field_deg: 32.15
- wavelength_um: 0.675
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon: a glass lens and a toric plastic lens. The plastic
lens is shaped so that the light meets it at small angles everywhere; then it reflects the same
share of the light over the whole scan line. Toric surfaces give it a different power across the
scan line: there it images the mirror facet onto the drum, so that a tilted facet does no harm. The
table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 675 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. The radius cell has r, the value on the axis. It is measured
  in the plane that contains the normal of the curve along the scan line.

## System

- Object at infinity.
- Stop: 65.935 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 32.15 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 999.73 | 20 | 1.51329 |  |
| 2 | sphere | -201.12 | 8 | air |  |
| 3 | toroid | y: -1673.39, x: -66.472 | 9.4 | 1.526878 | asphere |
| 4 | toroid | y: -523.255, x: -27.45 | 257.45 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -2390.37 | -6.5174E-07 | -5.95738E-11 | 7.3213E-15 |
| 4 | 44.4285 | -4.79575E-07 | -5.54604E-11 | 6.09421E-15 |

Change of the radius or curvature across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | -1.14176e-14 | 2.31489e-18 |
| 4 | 2.98296e-05 | -8.18476e-09 | -8.20907e-13 | -4.37261e-16 | -1.00347e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 270 | mm | 1.08 | printed | data of Numerical example 1, Table 3, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 22.2 deg | 104.6 | mm | 0.5 | printed | table of the reflectance, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Table 3 prints the first row (Ru of surface 3) garbled: -2.39037D+033, without the first number.
  The row for the other side has all numbers and is the same otherwise.
- The patent prints 93.08 mm from the center of the polygon to surface 1 and 360.785 mm from the
  turning point of the light to the drum. The difference to the sum of the distances puts the
  turning point 27.145 mm in front of the center, 65.935 mm from surface 1.
- K: the patent writes the formula without the letter k. As the usual conic constant it gives the
  flatter field.
- Check over the whole scan up to 32.15 degrees, both sides: along the scan line the focus stays
  within 0.9 mm of the drum. Across it the focus lies between -12.3 and +2.5 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 2.62 and 2.77.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.77: the
  image lies 259.9 mm behind the lens, the drum 257.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
