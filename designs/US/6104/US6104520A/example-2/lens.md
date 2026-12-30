# Laser scanning lens, 2 elements, 270 mm

- lens: US6104520A/example-2
- source: US6104520A
- example: Numerical example 2, Table 5, in text.md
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
- The two halves of the lens have different aspheric terms. A4 and so on are for the side u of the
  patent (Y positive), A4e and so on for the side l of the patent (Y negative). On that side K is
  63.506 for surface 3, -205.595 for surface 4.
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. The radius cell has r, the value on the axis. It is measured
  in the plane that contains the normal of the curve along the scan line. D2s and so on are for the
  side u of the patent (Y positive), D2e and so on for the side l of the patent (Y negative).

## System

- Object at infinity.
- Stop: 73.555 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 32.15 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 1010.1 | 13 | 1.51329 |  |
| 2 | sphere | -188.84 | 11.6 | air |  |
| 3 | toroid | y: -1643, x: -67.505 | 7.5 | 1.526878 | asphere |
| 4 | toroid | y: -623.068, x: -28.151 | 255.276 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1596.95 | -6.39227E-07 | -6.286E-11 | 9.6966E-15 | -1.44013E-18 |
| 4 | -1.55043 | -5.32168E-07 | -6.53181E-11 | 1.00333E-14 | -1.3688E-18 |

Aspheric terms along the scan line on the side l of the patent (Y negative), in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 3 | -4.78968e-07 | -1.64277e-10 | 2.96768e-14 | -2.53648e-18 |
| 4 | -5.30889e-07 | -1.19881e-10 | 2.07908e-14 | -1.83334e-18 |

Change of the radius or curvature across the scan line:

| surface | D2s | D4s | D6s | D8s | D2e | D4e | D6e | D8e |
|---|---|---|---|---|---|---|---|---|
| 4 | 2.83666e-05 | -9.67696e-09 | 2.70159e-12 | -9.80021e-17 | 3.11124e-05 | -1.10043e-08 | 3.19037e-12 | -1.50495e-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 270 | mm | 1.08 | printed | data of Numerical example 2, Table 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent prints 100.7 mm from the center of the polygon to surface 1 and 360.931 mm from the
  turning point of the light to the drum. The difference to the sum of the distances puts the
  turning point 27.145 mm in front of the center, 73.555 mm from surface 1.
- K: the patent writes the formula without the letter k. As the usual conic constant it gives the
  flatter field.
- Check over the whole scan up to 32.15 degrees, both sides: along the scan line the focus stays
  within 0.9 mm of the drum. Across it the focus lies between -14.6 and +1.9 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 2.51 and 2.64.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.64: the
  image lies 257.2 mm behind the lens, the drum 255.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
