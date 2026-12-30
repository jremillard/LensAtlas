# Laser scanning lens, 2 elements with a long toric lens, f 175 mm

- lens: US5745277A/example-1
- source: US5745277A
- example: Example 1
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 37.5
- half_field_deg: 36.0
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
- Stop: 19.6 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -77.4 | 10 | 1.51 | element 1, asphere |
| 2 | sphere | -43.1 | 118.2 | air | asphere |
| 3 | toroid | y: -421.6, x: 24.2 | 6 | 1.52 | element 2 |
| 4 | sphere | -487.5 | 60.2075 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.82805 | 1.03575E-06 | 1.23933E-09 | -1.97891E-12 | -2.51182E-15 |
| 2 | -0.46423 | 7.38887E-07 | 4.24684E-10 | 1.39509E-12 | -1.85545E-15 |
| 4 | 0 | -1.50743E-07 | 6.33546E-12 | -4.91801E-16 | 1.57302E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 175 | mm | 1.4 | printed | example 1, rounded numbers |
| h | height of the chief ray along the scan line | mirror 19.6 mm in front of surface 1, beam at 36.0 deg | 110 | mm | 1.5 | printed | focal length times angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed scanning angle is the turn of the mirror. The light turns by twice as much, so the
  half field is 36.0 degrees; focal length times this angle is 110.0 mm.
- The table prints the last term G of surface 2 as -1.85545E-12. -1.85545E-15 is right: with it the
  focus stays within 0.4 mm over the whole scan, as printed the light runs apart.
- Check over the scan up to 36 degrees: along the scan line the focus lies between -0.3 and +0.1 mm
  from the drum, across it between -2.0 and -1.0 mm if the line focus stands exactly on the mirror.
  The spot is at 110.53 mm at the end.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
