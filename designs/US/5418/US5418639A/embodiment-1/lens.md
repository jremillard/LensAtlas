# Laser scanning lens, 2 elements

- lens: US5418639A/embodiment-1
- source: US5418639A
- example: First embodiment, in text.md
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
- Stop: 56 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -909.205 | 6.5 | 1.704 |  |
| 2 | even asphere | -118.186 | 6 | air | asphere |
| 3 | toroid | y: -115, x: 41.08 | 9 | 1.48595 |  |
| 4 | even asphere | -120.064 | 193 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.25484 | 8.9742E-07 | -3.6272E-10 | 2.9111E-13 | -6.4822E-17 |
| 4 | -9.09304 | -1.574E-06 | 2.9031E-10 | -1.0174E-13 | -1.3436E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_across | magnification across the scan line, from the turning mirror to the drum | size, without sign | 3.03 |  | 0.01 | printed | embodiment 1, lateral magnification, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent says how the radius across the scan line changes along surface 3: k(+) = -0.0049620 on
  one side and k(-) = -0.10420 on the other. This change is not in the prescription, only the radius
  on the axis.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -3.03: the
  image lies 193.0 mm behind the lens, the drum 193.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
