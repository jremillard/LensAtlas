# Laser scanning lens, 2 elements, 179.78 mm, f/69.7

- lens: US5200850A/embodiment-1
- source: US5200850A
- example: Embodiment 1, Table 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.78
- f_number: 69.7
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of two lenses. Toric surfaces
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
- Stop: 64.37 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -1389.664 | 15.96 | 1.48479 |  |
| 2 | even asphere | -83.309 | 130 | air | asphere |
| 3 | toroid | y: 478.738, x: 20.719 | 10.22 | 1.48479 |  |
| 4 | even asphere | 542.524 | 44.5 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.32814 | 6.80793E-09 | 0 | 0 | 0 |
| 4 | -8.08814 | -2.1592E-08 | -4.09928E-12 | 3.47727E-16 | -1.07267E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 179.78 | mm | 0.719 | printed | data of Embodiment 1, Table 1, in text.md |
| magnification_x | magnification across the scan line, from the line at the mirror to the drum |  | -0.336 |  | 0.02 | printed | Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line a cylinder lens of 50.1 mm focal length makes a line 10.44 mm in front of the
  turning mirror (L in the patent). That is the object of the lens in this direction.
- The F-number across the scan line is 70.
- A4 of surface 4 is printed -2.15920e-6. With it the light at the edge of the scan does not get
  through. With -2.1592e-8 the beam stays sharp along the whole scan, so the printed power of ten is
  a misprint.
- The drum stands 0.4 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
