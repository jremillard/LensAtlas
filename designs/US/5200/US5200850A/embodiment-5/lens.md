# Laser scanning lens, 3 elements, 179.85 mm, f/69.7

- lens: US5200850A/embodiment-5
- source: US5200850A
- example: Embodiment 5, Table 9, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.85
- f_number: 69.7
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
- Stop: 55.55 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1000 | 8.15 | 1.48479 | asphere |
| 2 | sphere | -263.618 | 2.17 | air |  |
| 3 | sphere | -1430.844 | 12.6 | 1.48479 |  |
| 4 | sphere | -132 | 132.29 | air |  |
| 5 | toroid | y: -1774.426, x: 15.4 | 5 | 1.48479 |  |
| 6 | sphere | -1774.426 | 39.24 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.32543 | -1.03486E-07 | 1.53108E-11 | -1.09097E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 179.85 | mm | 0.719 | printed | data of Embodiment 5, Table 9, in text.md |
| magnification_x | magnification across the scan line, from the line at the mirror to the drum |  | -0.322 |  | 0.02 | printed | Table 10, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line a cylinder lens of 146.85 mm focal length makes a line 86.4 mm behind the
  turning mirror (L in the patent). That is the object of the lens in this direction.
- The F-number across the scan line is 69.7.
- The drum stands 0.5 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed `magnification_x` counts from the line that the cylinder lens makes, not from the
  mirror itself. That line lies 30.85 mm behind surface 1 (a virtual object): -0.324, as printed
  within the rounding.
