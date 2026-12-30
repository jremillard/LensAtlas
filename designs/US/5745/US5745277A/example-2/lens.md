# Laser scanning lens, 2 elements with a long toric lens, f 146 mm

- lens: US5745277A/example-2
- source: US5745277A
- example: Example 2
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 37.5
- half_field_deg: 43.2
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
- Stop: 23.1 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.2 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -104.6 | 13 | 1.51 | element 1, asphere |
| 2 | sphere | -45 | 96.2 | air | asphere |
| 3 | toroid | y: -528.3, x: 21.8 | 18 | 1.52 | element 2 |
| 4 | toroid | y: -495, x: -240.8 | 43.2274 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.51526 | 2.16455E-07 | -1.30064E-09 | -7.11922E-13 | 6.68585E-16 |
| 2 | -0.2017 | 1.17389E-07 | -4.21083E-10 | -2.71728E-13 | -5.67109E-16 |
| 4 | 0 | -1.66129E-07 | 3.19423E-12 | 2.94542E-16 | -2.83341E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 146 | mm | 1.168 | printed | example 2, rounded numbers |
| h | height of the chief ray along the scan line | mirror 23.1 mm in front of surface 1, beam at 43.2 deg | 110.1 | mm | 1.5 | printed | focal length times angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed scanning angle is the turn of the mirror. The light turns by twice as much, so the
  half field is 43.2 degrees; focal length times this angle is 110.1 mm.
- Check over the scan up to 43.2 degrees: along the scan line the focus lies between -0.1 and +0.7
  mm from the drum, across it between -0.6 and +0.2 mm if the line focus stands exactly on the
  mirror. The spot is at 109.66 mm at the end.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
