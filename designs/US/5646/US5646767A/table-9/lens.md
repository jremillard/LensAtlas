# Laser scanning lens, 3 elements, 135.5 mm, f/50

- lens: US5646767A/table-9
- source: US5646767A
- example: Table 9, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.5
- f_number: 50
- half_field_deg: 45.67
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
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 37 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.67 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2822 | 15.6 | 1.48617 | asphere |
| 2 | sphere | -105 | 2 | air |  |
| 3 | toroid | y: -270, x: 23.7 | 13.3 | 1.48617 |  |
| 4 | sphere | -107 | 64.5 | air |  |
| 5 | sphere | -711 | 5 | 1.48617 |  |
| 6 | sphere | -623 | 62.14 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 4.12 | -9.2E-08 | 2.77E-11 | -3.16E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 135.5 | mm | 0.7 | printed | data of Table 9, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 62.14 | mm | 0.249 | printed | data of Table 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- A slit stands 63.00 mm behind surface 4. It is left out here; the space is the sum of both parts.
- At the end of the scan (45.67 degrees) this table brings the light together 11 mm before the drum.
  One of the aspheric terms may be misprinted; the text does not prove which. The printed focal
  lengths of lens 1 (208.591 mm) and lens 2 (355.085 mm) come out exactly.
- The two first lenses are shifted by -1.4 mm and 1.5 mm across the scan line, and the first is
  tilted by -1.2 degrees. The table here is the lens without shift and tilt.
- Check of the scan: at 15.22, 30.45 and 45.67 degrees the beam lands at 35.9, 71.9 and 106.9 mm;
  the focal length times the angle gives 35.8, 71.7 and 107.5 mm.
- Across the scan line the image of the turning mirror lies 37.9 mm behind the lens, with a
  magnification of -2.25. The drum is at 62.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
