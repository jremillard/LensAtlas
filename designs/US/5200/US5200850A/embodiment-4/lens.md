# Laser scanning lens, 3 elements, 179.87 mm, f/69.6

- lens: US5200850A/embodiment-4
- source: US5200850A
- example: Embodiment 4, Table 7, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.87
- f_number: 69.6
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
- Stop: 55 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1000 | 8.35 | 1.48479 | asphere |
| 2 | sphere | -266.384 | 2 | air |  |
| 3 | sphere | -1000 | 12.48 | 1.48479 |  |
| 4 | toroid | y: -127.33, x: -29.8 | 126.66 | air |  |
| 5 | toroid | y: 413.302, x: 21.8 | 5 | 1.48479 |  |
| 6 | sphere | 408.76 | 45.51 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.43594 | -1.02285E-07 | 1.53885E-11 | -1.22494E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 179.87 | mm | 0.719 | printed | data of Embodiment 4, Table 7, in text.md |
| magnification_x | magnification across the scan line, from the line at the mirror to the drum |  | -0.818 |  | 0.02 | printed | Table 8, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line a cylinder lens of 78.32 mm focal length makes a line 17.87 mm behind the
  turning mirror (L in the patent). That is the object of the lens in this direction.
- The F-number across the scan line is 69.6.
- The drum stands 0.5 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed `magnification_x` counts from the line that the cylinder lens makes, not from the
  mirror itself. That line lies 37.13 mm in front of surface 1: -0.812, as printed within the
  rounding.
