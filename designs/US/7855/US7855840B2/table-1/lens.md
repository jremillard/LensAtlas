# Projection lens, 10 elements, 16.9 mm, f/1.49

- lens: US7855840B2/table-1
- source: US7855840B2
- example: Table 1 in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.9
- f_number: 1.49
- half_field_deg: 30.02
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Seiko Epson Corporation from the patent "Projection zoom lens and projection
type image display device". It has 10 elements and 3 aspheric surfaces. The focal length is 16.9 mm
at f/1.49, with a half field of 30.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1800 from surface 1.
- Stop: surface 10, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.905 | 1.8 | 1.6968 / 55.46 | element 1 |
| 2 | 20.354 | 2.8 | air |  |
| 3 | 21.5 | 2.2 | 1.53116 / 56.05 | element 2, asphere |
| 4 | 15.924 | 19.453 | air | asphere |
| 5 | 48.698 | 2.4 | 1.80518 / 25.46 | element 3 |
| 6 | 99.185 | 10.479 | air |  |
| 7 | 29.785 | 9.5 | 1.744 / 44.9 | element 4 |
| 8 | -28.405 | 1.3 | 1.8061 / 33.27 | element 5 |
| 9 | -160.096 | 13.425 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -41.932 | 1.4 | 1.834 / 37.34 | element 6, asphere |
| 12 | 279.293 | 2.471 | air |  |
| 13 | -18.688 | 1.3 | 1.80518 / 25.46 | element 7 |
| 14 | 62.475 | 6.3 | 1.48749 / 70.44 | element 8 |
| 15 | -21.319 | 0.2 | air |  |
| 16 | -491.272 | 6.876 | 1.6968 / 55.46 | element 9 |
| 17 | -23.102 | 1 | air |  |
| 18 | 37.982 | 5.4 | 1.58913 / 61.25 | element 10 |
| 19 | -153.553 | 6 | air |  |
| 20 | infinity | 25.75 | 1.5168 / 64.2 |  |
| 21 | infinity | 3.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.06533E-06 | -4.51412E-08 | 0 | 0 |
| 4 | -0.51432 | -1.10028E-05 | -8.14152E-08 | -1.18979E-12 | -7.39028E-15 |
| 11 | 0.724569 | -3.98807E-05 | -9.86541E-08 | 2.34401E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.9 | mm | 0.0676 | printed | the lens table of Table 1 |
| bf | paraxial image from the last surface of the table | object 1800 in front of surface 1 | 3.35 | mm | 0.0134 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07855840-1.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 16: 6.876 here, 6.879 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 3.36623). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent also prints the spaces of the other zoom positions: d4 = 19.453, 18.723, 18.707; d6 =
  10.479, 6.212, 1.5; d9 = 13.425, 13.906, 14.171; d13 = 1, 5.516, 9.979; d17 = 0, 0.00000206533,
  0.0000000451412.
