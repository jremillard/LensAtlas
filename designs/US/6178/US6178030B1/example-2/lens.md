# Laser scanning lens, 3 elements, 220 mm

- lens: US6178030B1/example-2
- source: US6178030B1
- example: Example 2, Table 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 220
- half_field_deg: 38.7
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Yamakawa, made of three lenses. Toric surfaces give it a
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
- Surface 1 is made by turning its curve along the scan line about an axis parallel to the scan
  line, surface 2 by turning its curve across the scan line about an axis across it.

## System

- Object at infinity.
- Stop: 50 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 38.7 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -34304.4, x: -39.855 | 15 | 1.51939 | asphere |
| 2 | toroid | y: -107.615, x: -22.792 | 13.46 | air |  |
| 3 | even asphere | -219.144 | 6.54 | 1.51939 | asphere |
| 4 | even asphere | -246.111 | 75.02 | air | asphere |
| 5 | toroid | y: infinity, x: 53.584 | 5 | 1.51118 |  |
| 6 | sphere | infinity | 125 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.009747 | 1.231291E-07 | -2.115946E-11 | 0 | 0 |
| 3 | -0.029443 | -1.507701E-06 | -6.730711E-10 | -1.898828E-15 | 3.113989E-18 |
| 4 | -0.141196 | -1.372381E-06 | -4.267528E-10 | 1.057222E-14 | 2.733868E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 220 | mm | 0.88 | printed | data of Example 2, Table 2, in text.md |
| magnification_t | magnification across the scan line (x) from the turning mirror to the drum |  | -1.616 |  | 0.00646 | printed | data of Example 2, Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent gives the conic as K, called eccentricity, where 1 is a sphere: K here is the printed
  value minus 1. With the printed values taken as they are the focus runs away at the ends of the
  scan.
- The distance to the drum is not printed. 125 mm is the focus along the scan line in all three
  examples.
- A4 of surface 4 is printed 1.372381e-6 without a minus sign. With it the focus along the scan line
  stays within 4 mm of the drum, without it it runs away by 100 mm and more; the other two examples
  have a minus sign there.
- Check of the scan: at 12.9, 25.8 and 38.7 degrees the beam lands at 49.5, 99.1 and 148.9 mm; the
  focal length times the angle gives 49.5, 99.1 and 148.6 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.62: the
  image lies 127.9 mm behind the lens, the drum 125.0 mm.
- Check over the whole scan up to 38.7 degrees on both sides: along the scan line the focus stays
  within 4.0 mm of the drum. Across it the focus lies between -3.0 and +2.9 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 1.23 and 1.62.
- The table was read by an AI from the text of the patent and traced before it was taken.
