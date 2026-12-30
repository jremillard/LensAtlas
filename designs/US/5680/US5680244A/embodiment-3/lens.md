# Laser scanning lens, 2 elements, 281 mm line

- lens: US5680244A/embodiment-3
- source: US5680244A
- example: Third embodiment, table 3
- type: laser scanning lens
- elements: 2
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

- Object at a distance of -150 from surface 1.
- Stop: 50 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -301.843 | 10 | 1.51118 | element 1 |
| 2 | 102.411 | 60 | air |  |
| 3 | 145.099 | 24 | 1.78571 | element 2, asphere |
| 4 | 350.334 | 264.915 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.544E-09 | -2.161E-12 | -2.714E-16 | 2.259E-20 |
| 4 | 0 | 1.116E-08 | 4.009E-12 | -5.743E-16 | 3.421E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -450 | mm | 1.8 | printed | table 3 |
| bf | distance from the last surface to the image |  | 264.915 | mm | 0.8 | printed | table 3 |
| h | height of the chief ray on the drum | mirror 50 mm in front of surface 1, beam at 23 deg | 140.282 | mm | 0.841692 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light that falls on the mirror is not parallel: it would come together 200 mm behind the
  mirror. So the object distance is -150 mm, on the image side of surface 1.
- Check over the scan up to 23 degrees: along the scan line the focus stays within 2.5 mm of the
  drum. The height at 23 degrees is 140.01 mm; the patent gives 140.282. At smaller angles the
  height is up to 14 % more than k times the angle: this comes from the radii and distances alone.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
