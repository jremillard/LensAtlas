# Camera lens, 6 elements, 16.388 mm, f/2

- lens: US12422649B2/table-10
- source: US12422649B2
- example: Table 10, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.388
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 6
elements and 2 aspheric surfaces. The focal length is 16.388 mm at f/2.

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
| 1 | 10.4956 | 3.5 | 1.59 / 61.16 | element 1, asphere |
| 2 | 13.5248 | 0.5959 | air | asphere |
| 3 | 20.375 | 0.652 | 1.65 / 33.84 | element 2, stop |
| 4 | 8.0569 | 5.5063 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 27.2596 | 6.3974 | 1.74 / 44.9 | element 3 |
| 7 | -13.7841 | 0.1 | air |  |
| 8 | 9.5146 | 3.3054 | 1.5 / 81.59 | element 4 |
| 9 | -17.1735 | 3.2279 | 1.67 / 32.18 | element 5 |
| 10 | 7.101 | 0.7613 | air |  |
| 11 | 13.9471 | 5.2316 | 1.59 / 61.25 | element 6 |
| 12 | 20.3652 | 0.5 | air |  |
| 13 | infinity | 0.55 | 1.52 / 64.21 |  |
| 14 | infinity | 2 | air |  |
| 15 | infinity | 0.5 | 1.52 / 64.21 |  |
| 16 | infinity | 1.2397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.0318 | -1.4341E-04 | -2.4664E-06 | -2.9068E-08 | -1.5591E-09 | 2.4521E-11 |
| 2 | -0.0325 | -1.3774E-04 | -3.8464E-06 | -1.1905E-07 | 1.5967E-09 | 3.4658E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.388 | mm | 0.0656 | printed | lens table of Table 10 in text.md |
| bf | paraxial focus from the last surface with power |  | 4.7879 | mm | 0.029 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
