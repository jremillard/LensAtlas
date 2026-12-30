# Laser scanning lens, 3 elements, 288 mm line

- lens: US5680244A/embodiment-2
- source: US5680244A
- example: Second embodiment, table 2
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 23
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for a laser printer, by Minolta. The beam already runs together when it meets the
mirror, so the lens has almost no power of its own or even a negative one, and the printer can be
shorter. The lens keeps the line sharp and the spot moving at even speed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -306 from surface 1.
- Stop: 24 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -112.242 | 10 | 1.51118 | element 1, asphere |
| 2 | -114.044 | 8 | air |  |
| 3 | 1642.414 | 10 | 1.51118 | element 2 |
| 4 | 119.379 | 40 | air |  |
| 5 | 127.693 | 24 | 1.78571 | element 3 |
| 6 | 271.134 | 319.585 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.337E-10 | 6.128E-10 | 8.094E-12 | -2.425E-14 |
| 6 | 0 | 7.22E-08 | 3.533E-12 | 3.663E-15 | -6.37E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image |  | 319.585 | mm | 0.8 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light that falls on the mirror is not parallel: it would come together 330 mm behind the
  mirror. So the object distance is -306 mm, on the image side of surface 1.
- Table 2 prints 309.585 for the last distance. 319.585 is right: the printed total length of
  435.585 mm needs it, and the image lies there.
- Check over the scan up to 23 degrees: along the scan line the focus stays within 4.0 mm of the
  drum. The height at 23 degrees is 149.43 mm; the patent gives 144.021. At smaller angles the
  height is up to 6 % more than k times the angle: this comes from the radii and distances alone.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
