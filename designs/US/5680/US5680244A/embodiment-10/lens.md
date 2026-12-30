# Laser scanning lens, 2 elements, 300 mm line

- lens: US5680244A/embodiment-10
- source: US5680244A
- example: Tenth embodiment, table 10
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

- Object at a distance of -265.423 from surface 1.
- Stop: 34.577 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1491.157 | 8 | 1.51118 | element 1 |
| 2 | 167.204 | 64 | air |  |
| 3 | 290.725 | 10 | 1.78571 | element 2 |
| 4 | 1298.904 | 157.47 | air | asphere |
| 5 | infinity | 5 | 1.51118 | element 3 |
| 6 | infinity | 131.446 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -8.155E-09 | -6.357E-14 | 1.385E-16 | 4.191E-20 | -1.235E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -4000 | mm | 16 | printed | table 10 |
| bf | distance from the last surface to the image |  | 131.446 | mm | 0.8 | printed | table 10 |
| h | height of the chief ray on the drum | mirror 34.577 mm in front of surface 1, beam at 23 deg | 150 | mm | 0.9 | printed | table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light that falls on the mirror is not parallel: it would come together 300 mm behind the
  mirror. So the object distance is -265.423 mm, on the image side of surface 1.
- Table 10 prints A8 and A10 of surface 4 as -1.385E-16 and -4.191E-20. With plus signs the focus
  stays within about 1 mm of the drum over the whole scan; as printed it runs away by 45 mm at the
  edge.
- Surfaces 5 and 6 are a flat window of 5 mm. Table 10 prints no index for it. The index of the
  first lens, 1.51118, is taken: with glass the image lies at the printed distance, without it 1.7
  mm away from it.
- Check over the scan up to 23 degrees: along the scan line the focus stays within 0.7 mm of the
  drum. The height at 23 degrees is 149.95 mm; the patent gives 150.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
