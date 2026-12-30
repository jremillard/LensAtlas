# Laser scanning lens, 3 elements, 135.37 mm

- lens: US5896218A/embodiment-1
- source: US5896218A
- example: First embodiment, Table 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.37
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
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The surface with terms across the scan line is made by turning its curve across the scan line, an
  arc with the term B4 x⁴ added, about an axis; the patent calls B4 the aspheric term of the
  sub-scanning plane.
- Surfaces 4 and 6 are turned about an axis across the scan line, surface 5 about an axis along it.

## System

- Object at infinity.
- Stop: 29.94 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1053 | 6.73 | 1.48617 | asphere |
| 2 | even asphere | -160.66 | 2.29 | air | asphere |
| 3 | sphere | infinity | 14.5 | 1.51072 |  |
| 4 | toroid | y: -100, x: -18.46 | 3 | air |  |
| 5 | toroid | y: -110, x: 26.1 | 4 | 1.48617 | shifted by -3.3 along the scan line |
| 6 | toroid | y: -142.58, x: 23.3 | 124.54 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 5.32 | -3.83E-06 | 2.1E-09 | -4.29E-13 |
| 2 | 10.56 | -2.25E-06 | 5.76E-10 | 1.18E-13 |

Terms across the scan line, added to the arc of the second radius:

| surface | x^4 y^0 |
|---|---|
| 6 | 4E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 135.37 | mm | 0.541 | printed | data of First embodiment, Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- In front of the turning mirror stands a cylinder lens that is not in the table here: radius 17.88
  mm across the scan line, then plane, 4.00 mm thick, index 1.51072, 32.00 mm from the mirror. It
  makes a line focus 0.4 mm behind the mirror, which moves the focus on the drum across the scan
  line towards the right place.
- Check of the scan: at 15.23, 30.47 and 45.7 degrees the beam lands at 36.0, 72.0 and 108.1 mm; the
  focal length times the angle gives 36.0, 72.0 and 108.0 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -3.05: the
  image lies 124.0 mm behind the lens, the drum 124.5 mm.
- Check over the whole scan up to 45.7 degrees on both sides: along the scan line the focus stays
  within 1.5 mm of the drum. Across it the focus lies between -17.9 and -0.6 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 2.65 and 3.05.
- The table was read by an AI from the text of the patent and traced before it was taken.
