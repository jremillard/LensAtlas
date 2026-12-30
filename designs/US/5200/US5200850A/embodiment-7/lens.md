# Laser scanning lens, 3 elements, 135.03 mm, f/50

- lens: US5200850A/embodiment-7
- source: US5200850A
- example: Embodiment 7, Table 13, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.03
- f_number: 50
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
- Stop: 40.4 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 850 | 13 | 1.48479 | asphere |
| 2 | sphere | -146.741 | 2 | air |  |
| 3 | sphere | -260.246 | 18 | 1.48479 |  |
| 4 | sphere | -86.452 | 76.63 | air |  |
| 5 | toroid | y: -962.549, x: 19.22 | 5 | 1.48479 |  |
| 6 | sphere | -961.03 | 49.68 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -3.3693 | -2.46288E-07 | 4.86578E-11 | -6.02851E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 135.03 | mm | 0.54 | printed | data of Embodiment 7, Table 13, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line a cylinder lens of 78.32 mm focal length makes a line 21.87 mm behind the
  turning mirror (L in the patent). That is the object of the lens in this direction.
- The F-number across the scan line is 50.3.
- The focal length is printed as 185.03 mm. The table gives 135.03 mm, and the later patent
  US5646767A prints 135.032 mm for the same lens.
- The drum stands 0.3 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
