# Laser scanning lens, 2 elements, 220 mm

- lens: US6233081B1/embodiment-1
- source: US6233081B1
- example: Data of the optical system on and after the optical deflector, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 220
- wavelength_um: 0.65
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at the wavelength of the laser, 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + B3 Y³ + …, with
  Y along the scan line and r the radius in the radius cell. It is measured in the plane parallel to
  the axis. This holds for surface 3.
- For surface 4 the terms are added to the radius itself: r(Y) = r + B2 Y² + B4 Y⁴ + …

## System

- Object at infinity.
- Stop: 52.87 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -312.6 | 31.4 | 1.52716 | asphere |
| 2 | even asphere | -82.95 | 78 | air | asphere |
| 3 | toroid | y: -500, x: -47.67 | 3.5 | 1.52716 | shifted by -0.41 along the scan line, asphere |
| 4 | toroid | y: -1000, x: -23.32 | 141.5 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.6671 | 1.7857E-07 | -1.0867E-12 | -3.1812E-14 | 3.7403E-18 |
| 2 | 0.0193 | 2.5031E-07 | 9.6058E-12 | 4.5447E-15 | -3.0343E-18 |
| 3 | -71.7319 | 4.3256E-08 | -5.9729E-13 | -1.2819E-16 | 5.7297E-21 |

Change of the curvature across the scan line, surface 3:

| surface | B2 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -4.72602E-07 | -8.38263E-10 | 9.04894E-11 | 4.37405E-13 | -6.01229E-15 | -6.46929E-17 | 2.5575E-20 | 3.04068E-21 | 2.36799E-29 |

Change of the radius across the scan line, surface 4:

| surface | B2 | B4 | B6 | B8 | B10 |
|---|---|---|---|---|---|
| 4 | -1.15557E-04 | -7.64287E-10 | 1.29011E-12 | -8.88372E-17 | -6.79872E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 220 | mm | 0.88 | printed | data of the optical system on and after the optical deflector, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The radius of surface 1 is printed 312.60 without a minus sign. With -312.60 the printed focal
  length of 220 mm and the distance to the drum follow; with 312.60 the focal length would be 131
  mm.
- The patent says that both surfaces of the second lens use the formula for the curvature. The terms
  of surface 4 only make sense as terms of the radius: then the focus across the scan line stays
  within 2 mm of the drum up to 30 degrees, with the other reading it runs away by 100 mm.
- Surface 3 also has printed terms of the 4th, 6th and higher orders across the scan line (C0 to M4,
  in text.md). They matter only for the edge of the beam and are left out of the table here.
- A flat soundproof glass, 2.01 mm thick with the index 1.51433, stands 25.44 mm behind the turning
  mirror, turned by 8 degrees. It is left out here; the distance from the mirror to surface 1 is the
  printed sum.
- Check of the scan: at 13, 26 and 39 degrees the beam lands at 49.9, 99.9 and 149.8 mm; the focal
  length times the angle gives 50.0, 100.0 and 149.9 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.1: the
  image lies 140.0 mm behind the lens, the drum 141.5 mm.
- Check over the whole scan up to 39 degrees on both sides: along the scan line the focus stays
  within 0.4 mm of the drum. Across it the focus lies between -2.0 and +9.6 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 1.06 and 1.12.
- The table was read by an AI from the text of the patent and traced before it was taken.
