# Projection lens, 15 elements, 8.2 mm, f/1.9

- lens: US7755843B2/embodiment-1
- source: US7755843B2
- example: Embodiment 1 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.2
- f_number: 1.9
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image projection
apparatus having the same". It has 15 elements and 4 aspheric surfaces. The focal length is 8.2 mm
at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.009 | 5.8 | 1.834 / 37.2 | element 1 |
| 2 | 45.394 | 12.968 | air |  |
| 3 | 84.627 | 5.7 | 1.84666 / 23.8 | element 2 |
| 4 | 102 | 0.6 | air |  |
| 5 | 75.93 | 3.5 | 1.834 / 37.2 | element 3 |
| 6 | 34.114 | 8.006 | air |  |
| 7 | 136.613 | 3.5 | 1.52996 / 55.8 | element 4, asphere |
| 8 | 29.63 | 17.026 | air | asphere |
| 9 | -54.652 | 2.7 | 1.6968 / 55.5 | element 5 |
| 10 | 77.677 | 17.158 | air |  |
| 11 | 222.213 | 9.5 | 1.834 / 37.2 | element 6 |
| 12 | -87.459 | 22.885 | air |  |
| 13 | 95.216 | 15 | 1.834 / 37.2 | element 7 |
| 14 | -49.911 | 2.5 | 1.84666 / 23.8 | element 8 |
| 15 | -160.223 | 40.672 | air |  |
| 16 | -29.741 | 1.6 | 1.84666 / 23.8 | element 9 |
| 17 | -77.424 | 0.6 | air |  |
| 18 | infinity | 3.946 | air | stop |
| 19 | 68.747 | 4.261 | 1.74077 / 27.8 | element 10 |
| 20 | -14.475 | 1.5 | 1.834 / 37.2 | element 11 |
| 21 | 62.155 | 4.655 | air |  |
| 22 | 54.696 | 6.973 | 1.48749 / 70.2 | element 12 |
| 23 | -17.825 | 1.5 | 1.84666 / 23.8 | element 13 |
| 24 | -39.866 | 0.15 | air |  |
| 25 | 88.677 | 6.367 | 1.48749 / 70.2 | element 14 |
| 26 | -26.695 | 0.5 | air |  |
| 27 | -367.912 | 4.2 | 1.58313 / 59.4 | element 15, asphere |
| 28 | -34.609 | 1 | air | asphere |
| 29 | infinity | 27.5 | 1.51633 / 64.1 |  |
| 30 | infinity | 9.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 1.824E-05 | -3.213E-08 | 3.673E-11 | -2.397E-14 | 9.314E-18 |
| 8 | 0 | 9.893E-06 | -3.337E-08 | 1.024E-11 | 1.865E-14 | -1.517E-17 |
| 27 | 0 | -2.433E-05 | -4.817E-08 | -2.374E-11 | -8.921E-13 | 2.211E-17 |
| 28 | 0 | -6.596E-06 | -3.374E-08 | -6.654E-11 | -4.123E-13 | -1.73E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.2 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 9.315 | mm | 0.0373 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07755843-1.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 3: 5.7 here, 5.8 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 9.22677). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent also prints the spaces of the other zoom positions: d10 = 17.158, 15.689; d12 = 22.885,
  17.061; d15 = 40.672, 46.05; d21 = 4.655, 0.912; d26 = 0.5, 6.157.
- Field: half of the angle on the plots of the patent.
