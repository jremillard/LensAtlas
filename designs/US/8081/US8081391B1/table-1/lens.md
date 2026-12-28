# Projection lens, 8 elements, 19.28 mm, f/2

- lens: US8081391B1/table-1
- source: US8081391B1
- example: Table 1 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.28
- f_number: 2
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujifilm Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 8 elements and 2 aspheric surfaces. The focal length is
19.28 mm at f/2, with a half field of 28.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -505.465 | 3.3 | 1.491 / 57.6 | element 1, asphere |
| 2 | 228.339 | 6 | air | asphere |
| 3 | -360.055 | 1.5 | 1.48749 / 70.5 | element 2 |
| 4 | 17.19 | 26.73 | air |  |
| 5 | 41.315 | 2.69 | 1.7725 / 49.6 | element 3 |
| 6 | -159.515 | 11.4 | air |  |
| 7 | infinity | 14.98 | air | stop |
| 8 | 6819.474 | 2.87 | 1.713 / 53.9 | element 4 |
| 9 | -35.618 | 2.09 | air |  |
| 10 | -24.429 | 1 | 1.76182 / 26.6 | element 5 |
| 11 | 50.961 | 1.74 | air |  |
| 12 | -80.651 | 4.06 | 1.713 / 53.9 | element 6 |
| 13 | -38.386 | 0.2 | air |  |
| 14 | 53.722 | 5.1 | 1.60311 / 60.6 | element 7 |
| 15 | -51.07 | 1.4 | air |  |
| 16 | 40.284 | 5.98 | 1.60311 / 60.6 | element 8 |
| 17 | infinity | 9.4 | air |  |
| 18 | infinity | 26 | 1.51633 / 64.1 |  |
| 19 | infinity | -0.1871 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1762.0037 | 1.3719124E-05 | 2.4610669E-05 | -4.1057965E-06 | 3.0940196E-07 | -1.0868151E-08 | 1.0507902E-10 | 2.1134006E-12 |
| 2 | -10512.48 | 1.6303474E-04 | -1.3420518E-05 | 1.0043368E-06 | -1.0977478E-07 | 1.1220476E-08 | -6.0191177E-10 | 1.2789507E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.28 | mm | 0.0771 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08081391-1.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 19.156. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The formula for the aspheric surfaces is a picture, so the text does not show it. The conic
  constant is read the usual way, 0 for a sphere.
- **Doubtful values:** the table gives other values than these: `f` (calculated 19.1564). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
