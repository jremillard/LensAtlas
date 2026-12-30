# Laser scanning lens, 2 elements

- lens: US5652670A/example-3
- source: US5652670A
- example: Third concrete example, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 43
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: y is along the scan line, x across it. Surface 3 (barrel type in the patent): the curve
  along the line is turned about an axis parallel to y, at the distance of the radius x. Surface 4
  (normal toroid): the circle across the line is turned about an axis parallel to x, at the distance
  of the radius y, so its radius x stays the same along the line.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 44.2 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 43 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -478 | 20 | 1.5721 |  |
| 2 | even asphere | -69.5 | 41.1 | air | asphere |
| 3 | toroid | y: -630, x: -34.82 | 4.2 | 1.5721 | asphere |
| 4 | toroid | y: -700, x: -18.16 | 99.3 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.551 | 5.277E-08 | -1.533E-12 | -4.06E-15 | -1.05E-18 |
| 3 | 15 | 1.81E-07 | -1.58E-11 | 1.069E-15 | -5.44E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image along the scan line, from the last surface |  | 99.3 | mm | 1 | printed | l2 of the example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The fourth example is left out: as printed the light does not get through the first lens, and the
  misprint was not found.
- Across the scan line the image of the turning mirror lies 106.9 mm behind the lens, with a
  magnification of -1.24. The drum is at 99.3 mm and the patent prints a magnification of 1.1, so
  one of the two radii across the line may be misprinted. No single change gives both; the table
  stays as printed. With surface 4 turned as described the light comes together 3 to 7 mm behind the
  drum up to 43 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
