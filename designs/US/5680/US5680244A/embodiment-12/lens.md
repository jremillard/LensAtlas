# Laser scanning lens, 2 elements, 220 mm line

- lens: US5680244A/embodiment-12
- source: US5680244A
- example: Twelfth embodiment, table 12
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 28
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

- Object at a distance of -204.404 from surface 1.
- Stop: 35.596 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -45.136 | 7.504 | 1.5188 | element 1, asphere |
| 2 | sphere | -50.792 | 45.828 | air | asphere |
| 3 | sphere | 243.05 | 8.658 | 1.5188 | element 2, asphere |
| 4 | toroid | y: 778.49, x: -34.78 | 157.3 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.1593E-06 | 4.3336E-10 | 2.2058E-13 | -4.2038E-16 |
| 2 | 0 | 3.0052E-06 | 1.182E-10 | 4.3851E-16 | -2.0373E-19 |
| 3 | 0 | -2.6469E-07 | -7.7142E-12 | -4.2646E-15 | 6.3451E-19 |
| 4 | 0 | -4.981E-07 | 5.0641E-11 | -1.6193E-14 | 1.21E-18 |

Change of the radius or curvature across the scan line:

| surface | D2 | D4 | D6 |
|---|---|---|---|
| 4 | 6E-07 | -2.9E-10 | -1.2E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 1105.2 | mm | 4.4208 | printed | table 12 |
| m | magnification along the scan line (y) | object distance as above | 0.94 |  | 0.01 | printed | table 12 |
| h | height of the chief ray on the drum along the scan line | mirror 35.596 mm in front of surface 1, beam at 28 deg | 110 | mm | 1.1 | printed | table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light that falls on the mirror is not parallel: it would come together 240 mm behind the
  mirror. So the object distance is -204.404 mm, on the image side of surface 1.
- Across the scan line the second lens alone has a focal length of 59.276 mm (printed). The mirror
  is imaged onto the drum with a magnification of -1.73; the image lies 158.2 mm behind the lens,
  the drum 157.3 mm.
- Check over the scan up to 28 degrees: along the scan line the focus stays within 0.8 mm of the
  drum. Across it the focus lies between -16.1 and +0.9 mm from the drum if the line focus stands
  exactly on the mirror.
- The formula for the terms across the scan line is only a picture in the patent. The text gives the
  curvature as c + 2a(2,0), which would mean twice the change written here. Tried on tables 12 to
  15, the single value keeps the focus across the scan line near the drum (table 14: within 2 mm),
  the double value does not.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
