# Camera lens, 5 elements, 6.71 mm

- lens: US9465201B2/example-6
- source: US9465201B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 4 aspheric surfaces. The focal length is 6.71 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.9270 | 1.61 | air |  |
| 2 | 4.7883 | 2.34 | air |  |
| 3 | 7.2369 | 2.5 | 1.85060 / 41.6 | element 1, asphere |
| 4 | -84.6258 | 1.49 | air | asphere |
| 5 | -4.6362 | 0.7 | 2.15400 / 17.2 | element 2 |
| 6 | -26.2712 | 0.8 | air |  |
| 7 | 47.6868 | 2.14 | 1.77377 / 47.2 | element 3, asphere |
| 8 | -6.1531 | 0.22 | air | asphere |
| 9 | 8.0598 | 2.43 | 1.88300 / 40.8 | element 4 |
| 10 | -31.7104 | 1.3 | air |  |
| 11 | -7.2656 | 0.9 | 1.71736 / 29.5 | element 5 |
| 12 | -1231.3327 | 0.946115 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 1.0255698 | -5.7707198E-04 | 8.7259295E-04 | -3.9327762E-04 | -6.9499378E-04 | 8.538962E-04 | -3.9181367E-04 | 8.2855165E-05 | -6.7870781E-06 |
| 4 | -11 | -1.8070847E-03 | 2.3699887E-03 | -1.0103365E-03 | -7.1087748E-04 | 1.0448722E-03 | -5.1383748E-04 | 1.1685276E-04 | -1.0341914E-05 |
| 7 | 7.699307 | -1.1580231E-03 | 2.2054103E-03 | -4.3144869E-04 | -4.5776063E-04 | 6.0752645E-04 | -2.8674919E-04 | 6.224201E-05 | -5.1590616E-06 |
| 8 | -0.5569126 | -9.0741481E-04 | 1.8533671E-03 | -6.9434971E-05 | -1.3531227E-03 | 1.251609E-03 | -4.8083763E-04 | 8.7121617E-05 | -6.058748E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.71 | mm | 0.0268 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 3.51 for the last distance. There the rays do not meet: they come together 0.9461
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 6, 7,
  8, 9, 10, 11, 12, 13.
