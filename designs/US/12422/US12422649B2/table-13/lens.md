# Camera lens, 6 elements, 16.419 mm, f/2.01

- lens: US12422649B2/table-13
- source: US12422649B2
- example: Table 13, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.419
- f_number: 2.01
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 6
elements and 2 aspheric surfaces. The focal length is 16.419 mm at f/2.01.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.4956 | 3.5 | 1.59 / 61.2 | element 1, asphere |
| 2 | 13.1776 | 0.461 | air | asphere |
| 3 | 22.1628 | 1.6857 | 1.65 / 33.8 | element 2, stop |
| 4 | 8.4036 | 5.9242 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 25.0004 | 4.7891 | 1.74 / 44.9 | element 3 |
| 7 | -14.9738 | 0.1 | air |  |
| 8 | 9.2999 | 3.3107 | 1.5 / 81.6 | element 4 |
| 9 | -18.7163 | 3.2584 | 1.67 / 32.2 | element 5 |
| 10 | 6.8644 | 0.7613 | air |  |
| 11 | 13.2091 | 5.2316 | 1.59 / 61.2 | element 6 |
| 12 | 22.0033 | 0.5 | air |  |
| 13 | infinity | 0.55 | 1.52 / 64.2 |  |
| 14 | infinity | 2 | air |  |
| 15 | infinity | 0.5 | 1.52 / 64.2 |  |
| 16 | infinity | 1.0183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.0004 | -1.3384E-04 | -2.6712E-06 | -1.7541E-08 | -9.6131E-10 | 9.0607E-12 |
| 2 | 0.0004 | -1.3375E-04 | -3.7233E-06 | -7.0089E-08 | 8.4213E-10 | 7.9111E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.419 | mm | 0.0657 | printed | lens table of Table 13 in text.md |
| bf | paraxial focus from the last surface with power |  | 4.5683 | mm | 0.034 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
