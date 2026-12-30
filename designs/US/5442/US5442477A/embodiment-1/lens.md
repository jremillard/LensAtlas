# Laser scanning lens, 3 elements, 144.56 mm

- lens: US5442477A/embodiment-1
- source: US5442477A
- example: Embodiment 1, Table 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 144.56
- half_field_deg: 42.68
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
- Stop: 45 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 42.68 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -125.4 | 6.5 | 1.48617 | asphere |
| 2 | sphere | -94 | 3 | air |  |
| 3 | sphere | infinity | 21.5 | 1.63552 |  |
| 4 | sphere | -113.6 | 89.9 | air |  |
| 5 | toroid | y: -1100, x: 20.9 | 5 | 1.48617 |  |
| 6 | sphere | -1260 | 50 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 3.104 | 1.47E-07 | 2.7E-11 | 7.5E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 144.56 | mm | 0.578 | printed | data of Embodiment 1, Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent says that the radius across the scan line grows toward the ends of that lens. It prints
  only the value in the middle.
- Check of the scan: at 14.23, 28.45 and 42.68 degrees the beam lands at 35.9, 72.0 and 108.0 mm;
  the focal length times the angle gives 35.9, 71.8 and 107.7 mm.
- The drum stands 0.2 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.464:
  the image lies 49.9 mm behind the lens, the drum 50.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
