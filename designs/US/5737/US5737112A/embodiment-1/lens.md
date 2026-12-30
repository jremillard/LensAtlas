# Laser scanning lens, 3 elements, 135.37 mm

- lens: US5737112A/embodiment-1
- source: US5737112A
- example: First embodiment, Table 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.37
- half_field_deg: 45.7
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
- Stop: 29.94 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.7 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1053 | 6.73 | 1.48617 | asphere |
| 2 | even asphere | -160.66 | 2.29 | air | asphere |
| 3 | sphere | infinity | 14.5 | 1.51072 |  |
| 4 | toroid | y: -100, x: -18.46 | 3 | air |  |
| 5 | toroid | y: -110, x: 26.1 | 4 | 1.48617 |  |
| 6 | toroid | y: -142.58, x: 23.3 | 124.54 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 5.32 | -3.83E-06 | 2.1E-09 | -4.29E-13 |
| 2 | 10.56 | -2.25E-06 | 5.76E-10 | 1.18E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 135.37 | mm | 0.541 | printed | data of First embodiment, Table 1, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 124.54 | mm | 0.498 | printed | data of First embodiment, Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The half field follows from a scan of 216 mm with the printed 135.5 mm per radian.
- The last surface also has a small aspheric term across the scan line. It is left out; it is not
  needed for the focus.
- A cylinder lens in front of the turning mirror (radius 17.88 mm across the scan line) is left out.
  The third lens is shifted by 3.30 mm across the scan line, which straightens the scan line; the
  table is the lens without the shift.
- The lens of Tables 2 to 7 is that of US5541760A/embodiment-8. Those tables only move one small
  aspheric term from surface to surface.
- Check of the scan: at 15.23, 30.47 and 45.7 degrees the beam lands at 36.0, 72.0 and 108.1 mm; the
  focal length times the angle gives 36.0, 72.0 and 108.0 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -3.05: the
  image lies 124.0 mm behind the lens, the drum 124.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
