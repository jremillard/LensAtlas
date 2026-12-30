# Laser scanning lens, 3 elements, 180.01 mm, f/69.8

- lens: US5200850A/embodiment-2
- source: US5200850A
- example: Embodiment 2, Table 3, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180.01
- f_number: 69.8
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

## System

- Object at infinity.
- Stop: 61.21 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -364.477 | 9.28 | 1.48479 |  |
| 2 | sphere | -128.234 | 2 | air |  |
| 3 | sphere | 1341.631 | 12.25 | 1.48479 |  |
| 4 | sphere | -176.937 | 126.81 | air |  |
| 5 | toroid | y: 704.054, x: 20.222 | 5 | 1.48479 |  |
| 6 | sphere | 758.086 | 46.16 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 180.01 | mm | 0.72 | printed | data of Embodiment 2, Table 3, in text.md |
| magnification_x | magnification across the scan line, from the line at the mirror to the drum |  | -0.325 |  | 0.02 | printed | Table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line a cylinder lens of 50.01 mm focal length makes a line 10.44 mm in front of
  the turning mirror (L in the patent). That is the object of the lens in this direction.
- The F-number across the scan line is 70.6.
- Radius 4 is printed "0176.937". It is -176.937: that gives the printed focal lengths of 326.3 mm
  for this lens and 180.01 mm for the whole.
- The drum stands 0.5 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
