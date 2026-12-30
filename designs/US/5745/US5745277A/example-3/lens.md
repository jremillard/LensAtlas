# Laser scanning lens, 2 elements with a long toric lens, f 145 mm

- lens: US5745277A/example-3
- source: US5745277A
- example: Example 3
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 37.5
- half_field_deg: 43.4
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for a laser printer, by Matsushita (Panasonic). A small aspheric lens near the
mirror does the work along the scan line. A long narrow toric lens far away near the drum works
across it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve along the scan line is
  turned about an axis parallel to the scan line. The patent does not say this; with it the light
  stays sharp across the scan line.

## System

- Object at infinity.
- Stop: 23 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.4 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -104.1 | 12.9 | 1.51 | element 1, asphere |
| 2 | sphere | -44.8 | 95.7 | air | asphere |
| 3 | toroid | y: -525.8, x: 21.7 | 17.9 | 1.52 | element 2 |
| 4 | toroid | y: -492.6, x: -239.6 | 43.1696 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.51526 | 4.58412E-07 | -1.40979E-09 | -1.10948E-12 | 8.51806E-16 |
| 2 | -0.201696 | 1.48629E-07 | -2.29345E-10 | -2.96234E-13 | -7.9603E-16 |
| 4 | 0 | -1.66216E-07 | 3.07831E-12 | 2.45722E-16 | -2.33873E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 145 | mm | 1.16 | printed | example 3, rounded numbers |
| h | height of the chief ray along the scan line | mirror 23 mm in front of surface 1, beam at 43.4 deg | 109.8 | mm | 1.5 | printed | focal length times angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed scanning angle is the turn of the mirror. The light turns by twice as much, so the
  half field is 43.4 degrees; focal length times this angle is 109.8 mm; the patent gives 108 mm for
  the largest height.
- The table prints the conic constant of surface 2 as -2.01696. -0.201696 is right (example 2 has
  -0.20170): with it the focus stays within 0.9 mm over the whole scan, as printed it runs 100 mm
  away.
- The lens is shifted along the scan line by 0.3 mm (YD) against the mirror, because the turning
  point of the mirror moves. This is left out here.
- Check over the scan up to 43.4 degrees: along the scan line the focus lies between -0.1 and +0.8
  mm from the drum, across it between -0.7 and +0.1 mm if the line focus stands exactly on the
  mirror. The spot is at 109.72 mm at the end.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
