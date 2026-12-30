# Laser scanning lens, 2 elements, 188 mm (older design)

- lens: US6104520A/prior-art
- source: US6104520A
- example: Prior art, Table 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, conic, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 188
- half_field_deg: 45.4
- wavelength_um: 0.675
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon: a glass lens and a toric plastic lens. It is the
older design that the patent compares with: its plastic lens reflects up to 15 percent more or less
light at the ends of the line. Toric surfaces give it a different power across the scan line: there
it images the mirror facet onto the drum, so that a tilted facet does no harm. The table runs from
the turning mirror to the drum.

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
  in the plane that contains the normal of the curve along the scan line. D2s and so on are for the
  side u of the patent (Y positive), D2e and so on for the side l of the patent (Y negative).

## System

- Object at infinity.
- Stop: 55.18000000000001 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.4 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 988.25 | 24 | 1.51329 |  |
| 2 | sphere | -135.8 | 5 | air |  |
| 3 | toroid | y: -1334.558, x: -42.984 | 7.5 | 1.52179 | asphere |
| 4 | toroid | y: -347.83, x: -20.74 | 177.98 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -731.256 | -1.0371E-07 | 4.81636E-12 | -4.38844E-16 |
| 4 | 9.08635 | 0 | 0 | 0 |

Change of the radius or curvature across the scan line:

| surface | D2s | D4s | D6s | D8s | D2e | D4e | D6e | D8e |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.57119e-05 | 1.76472e-08 | -3.10098e-12 | 2.14963e-16 | -5.70695e-05 | 9.39237e-09 | -8.47573e-13 | 1.35957e-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 188 | mm | 0.752 | printed | data of Prior art, Table 1, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 35 deg | 114.9 | mm | 0.5 | printed | table of the reflectance, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent prints 73.93 mm from the center of the hexagonal polygon (50 mm in diameter, light
  folded by 60 degrees) to surface 1, and not the place of the turning point. From these numbers it
  lies 18.75 mm in front of the center; that is calculated, not printed.
- K: the patent writes the formula without the letter k. As the usual conic constant it gives the
  flatter field.
- Check over the whole scan up to 45.4 degrees, both sides: along the scan line the focus stays
  within 1.0 mm of the drum. Across it the focus lies between -10.8 and +0.6 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 1.87 and 2.18.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.18: the
  image lies 178.6 mm behind the lens, the drum 178.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
