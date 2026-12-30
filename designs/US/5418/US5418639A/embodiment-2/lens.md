# Laser scanning lens, 2 elements

- lens: US5418639A/embodiment-2
- source: US5418639A
- example: Second embodiment, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

A lens for laser printers, by Konica, made of two lenses. The beam moves evenly over the drum while
the mirror turns. Toric surfaces give it a different power across the scan line: there it images the
mirror facet onto the drum, so that a tilted facet does no harm. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 28.7 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -65.066 | 6.5 | 1.48595 |  |
| 2 | even asphere | -38.696 | 92 | air | asphere |
| 3 | toroid | y: -290, x: 30.07 | 3 | 1.48595 |  |
| 4 | even asphere | -657.208 | 103.5 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.33158 | 3.9988E-11 | -3.0836E-10 | -9E-15 | 3.5036E-20 |
| 4 | -0.13115 | -2.3645E-07 | 1.6326E-11 | -1.5765E-15 | 5.8274E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_across | magnification across the scan line, from the turning mirror to the drum | size, without sign | 0.99 |  | 0.01 | printed | embodiment 2, lateral magnification, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent says how the radius across the scan line changes along surface 3: k(+) = 0.0066159 on
  one side and k(-) = -0.016540 on the other. This change is not in the prescription, only the
  radius on the axis.
- The third to fifth embodiment have the same lens data except for that change, according to the
  text. The text names the first embodiment as the one with the same data, but their magnification
  0.99 is that of this one.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.99: the
  image lies 103.5 mm behind the lens, the drum 103.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
