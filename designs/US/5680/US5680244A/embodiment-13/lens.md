# Laser scanning lens, 2 elements, 220 mm line

- lens: US5680244A/embodiment-13
- source: US5680244A
- example: Thirteenth embodiment, table 13
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 26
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

- Object at a distance of -165.904 from surface 1.
- Stop: 39.096 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 158.34 | 3 | 1.5188 | element 1 |
| 2 | sphere | 80.185 | 35.187 | air | asphere |
| 3 | sphere | 110.95 | 10 | 1.5188 | element 2, asphere |
| 4 | toroid | y: 220.53, x: -34.74 | 162.94 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.5493E-07 | 4.1357E-10 | 6.3071E-15 | 1.6306E-18 | -2.4491E-21 |
| 3 | 0 | -1.9803E-06 | 1.8423E-12 | 2.1078E-14 | 2.6081E-18 | 2.4297E-22 |
| 4 | 0 | -1.8463E-06 | -3.7616E-11 | 2.6739E-15 | -9.637E-19 | -1.7325E-21 |

Change of the radius or curvature across the scan line:

| surface | D2 | D4 | D6 | D8 |
|---|---|---|---|---|
| 4 | -9.5E-07 | -1.545E-09 | 2E-15 | -5E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | -1803.6 | mm | 7.2144 | printed | table 13 |
| m | magnification along the scan line (y) | object distance as above | 1.18 |  | 0.01 | printed | table 13 |
| h | height of the chief ray on the drum along the scan line | mirror 39.096 mm in front of surface 1, beam at 26 deg | 110 | mm | 1.1 | printed | table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light that falls on the mirror is not parallel: it would come together 205 mm behind the
  mirror. So the object distance is -165.904 mm, on the image side of surface 1.
- Across the scan line the second lens alone has a focal length of 52.217 mm (printed). The mirror
  is imaged onto the drum with a magnification of -1.91; the image lies 164.1 mm behind the lens,
  the drum 162.94 mm.
- Check over the scan up to 26 degrees: along the scan line the focus stays within 0.7 mm of the
  drum. Across it the focus lies between -1.1 and +14.5 mm from the drum if the line focus stands
  exactly on the mirror.
- The formula for the terms across the scan line is only a picture in the patent. The text gives the
  curvature as c + 2a(2,0), which would mean twice the change written here. Tried on tables 12 to
  15, the single value keeps the focus across the scan line near the drum (table 14: within 2 mm),
  the double value does not.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
