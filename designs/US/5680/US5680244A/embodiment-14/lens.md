# Laser scanning lens, 2 elements, 290 mm line

- lens: US5680244A/embodiment-14
- source: US5680244A
- example: Fourteenth embodiment, table 14
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 30
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for a laser printer, by Minolta, with two plastic lenses. The beam already runs
together when it meets the mirror. The last surface has a different, much stronger curve across the
scan line; there it images the mirror facet onto the drum, so that a tilted facet does no harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- The curvature across the scan line changes along it: 1/r'(Y) = 1/r + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8
  Y⁸, with Y along the scan line. It is measured in the plane that contains the normal of the curve
  along the scan line.

## System

- Object at a distance of -324 from surface 1.
- Stop: 40 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -63.713 | 8 | 1.5188 | element 1, asphere |
| 2 | sphere | -66.796 | 57 | air | asphere |
| 3 | sphere | 740.94 | 10.5 | 1.5188 | element 2, asphere |
| 4 | toroid | y: -865.51, x: -39.82 | 207.51 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.7561E-06 | 1.091E-10 | -3.9438E-15 | -9.3906E-17 |
| 2 | 0 | 2.5704E-06 | 4.9323E-11 | -1.3464E-15 | -4.1707E-18 |
| 3 | 0 | -1.1207E-07 | -1.8372E-11 | 2.0791E-15 | 6.6853E-21 |
| 4 | 0 | -2.7746E-07 | 7.0722E-12 | -2.5285E-15 | 2.0263E-19 |

Change of the radius or curvature across the scan line:

| surface | D2 | D4 | D6 |
|---|---|---|---|
| 4 | 5.5E-07 | -1.63E-10 | 5.8E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 761.61 | mm | 3.04644 | printed | table 14 |
| m | magnification along the scan line (y) | object distance as above | 0.77 |  | 0.01 | printed | table 14 |
| h | height of the chief ray on the drum along the scan line | mirror 40 mm in front of surface 1, beam at 30 deg | 145 | mm | 1.45 | printed | table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light that falls on the mirror is not parallel: it would come together 364 mm behind the
  mirror. So the object distance is -324 mm, on the image side of surface 1.
- Table 14 prints the focal lengths of the two lenses in each other's place: 771.15 mm belongs to
  the second lens, -23410.7 mm to the first.
- Across the scan line the second lens alone has a focal length of 73.173 mm (printed). The mirror
  is imaged onto the drum with a magnification of -1.94; the image lies 209.0 mm behind the lens,
  the drum 207.51 mm.
- Check over the scan up to 30 degrees: along the scan line the focus stays within 0.9 mm of the
  drum. Across it the focus lies between -1.1 and +1.5 mm from the drum if the line focus stands
  exactly on the mirror.
- The formula for the terms across the scan line is only a picture in the patent. The text gives the
  curvature as c + 2a(2,0), which would mean twice the change written here. Tried on tables 12 to
  15, the single value keeps the focus across the scan line near the drum (table 14: within 2 mm),
  the double value does not.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
