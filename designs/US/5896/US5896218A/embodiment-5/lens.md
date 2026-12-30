# Laser scanning lens, 3 elements, 135.39 mm

- lens: US5896218A/embodiment-5
- source: US5896218A
- example: Fifth embodiment, Table 5, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.39
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of three lenses. Toric surfaces
give it a different power across the scan line: there it images the mirror facet onto the drum, so
that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The surface with terms across the scan line is made by turning its curve across the scan line, an
  arc with the term B4 x⁴ added, about an axis; the patent calls B4 the aspheric term of the
  sub-scanning plane.
- Surfaces 1 and 2 are turned about an axis along the scan line, surfaces 4 and 5 about an axis
  across it.

## System

- Object at infinity.
- Stop: 31 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 536.1, x: -50 | 5.46 | 1.48617 | asphere |
| 2 | toroid | y: -385.76, x: 180.6 | 2 | air | asphere |
| 3 | toroid | y: infinity, x: -70 | 14.4 | 1.51072 |  |
| 4 | toroid | y: -94.9, x: -13.56 | 0.1 | 1.51350 | plastic layer |
| 5 | toroid | y: -95, x: -13.56 | 131.54 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 5.2 | -4.54E-06 | 1.882E-09 | -2.91E-13 |
| 2 | 22 | -3.25E-06 | 7.22E-10 | 0 |

Terms across the scan line, added to the arc of the second radius:

| surface | x^4 y^0 |
|---|---|
| 5 | 4E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 135.39 | mm | 0.542 | printed | data of Fifth embodiment, Table 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- In front of the turning mirror stands a cylinder lens that is not in the table here: radius 17.88
  mm across the scan line, then plane, 4.00 mm thick, index 1.51072, 33.50 mm from the mirror. It
  makes a line focus 1.1 mm in front of the mirror, which moves the focus on the drum across the
  scan line towards the right place.
- Check of the scan: at 15.23, 30.47 and 45.7 degrees the beam lands at 36.0, 72.1 and 108.1 mm; the
  focal length times the angle gives 36.0, 72.0 and 108.0 mm.
- Across the scan line the image of the turning mirror lies 143.6 mm behind the lens, with a
  magnification of -2.63. The drum is at 131.5 mm.
- Check over the whole scan up to 45.7 degrees on both sides: along the scan line the focus stays
  within 1.6 mm of the drum. Across it the focus lies between -2.1 and +12.1 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 2.29 and 2.63.
- The table was read by an AI from the text of the patent and traced before it was taken.
