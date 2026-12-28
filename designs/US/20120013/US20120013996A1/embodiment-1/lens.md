# Zoom lens, 14 elements, 8.05 to 15.14 mm, f/4.12

- lens: US20120013996A1/embodiment-1
- source: US20120013996A1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.05 to 15.14
- f_number: 4.12
- half_field_deg: 87.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "OPTICAL SYSTEM HAVING FISHEYE ZOOM LENS AND
OPTICAL APPARATUS HAVING THE OPTICAL SYSTEM". It has 14 elements and one aspheric surface. The focal
length is 8.05 to 15.14 mm at f/4.12, with a half field of 87.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d27 |
|---|---|---|---|---|---|
| 1 | 8.05 | 4.12 | 87.5 | 20.89 | 40.25 |
| 2 | 11.85 | 4.12 | 87.5 | 9.25 | 49.58 |
| 3 | 15.14 | 4.12 | 87.5 | 3.89 | 57.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.84 | 2.5 | 1.804 / 46.6 | element 1 |
| 2 | 17.282 | 14.64 | air |  |
| 3 | 129.723 | 1.61 | 1.59282 / 68.6 | element 2 |
| 4 | 21.61 | 6.44 | air |  |
| 5 | -86.935 | 1.36 | 1.59282 / 68.6 | element 3 |
| 6 | 31.102 | 0.15 | air |  |
| 7 | 22.525 | 7.45 | 1.80518 / 25.4 | element 4 |
| 8 | -110.226 | 5.82 | air |  |
| 9 | -31.089 | 1.2 | 1.85135 / 40.1 | element 5, asphere |
| 10 | -844.34 | d10 | air |  |
| 11 | infinity | 1.46 | air |  |
| 12 | 43.413 | 1.62 | 1.883 / 40.8 | element 6 |
| 13 | -94.26 | 1.85 | air |  |
| 14 | infinity | 1.7 | air | stop |
| 15 | -19.292 | 0.75 | 1.883 / 40.8 | element 7 |
| 16 | 32.493 | 3.22 | 1.51823 / 58.9 | element 8 |
| 17 | -20.261 | 0.2 | air |  |
| 18 | 194.716 | 4.25 | 1.48749 / 70.2 | element 9 |
| 19 | -12.377 | 0.8 | 1.883 / 40.8 | element 10 |
| 20 | -27.182 | 0.2 | air |  |
| 21 | 712.893 | 3.28 | 1.5927 / 35.3 | element 11 |
| 22 | -21.62 | 0.35 | air |  |
| 23 | -60941.798 | 0.93 | 1.834 / 37.2 | element 12 |
| 24 | 28.231 | 4.77 | 1.497 / 81.5 | element 13 |
| 25 | -34.279 | 0.2 | air |  |
| 26 | -80910.795 | 1.68 | 1.48749 / 70.2 | element 14 |
| 27 | -87.072 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -6.64162E-06 | 2.58871E-08 | -8.99837E-10 | 1.12233E-11 | -5.07106E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.05 | mm | 0.0322 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.25 | mm | 0.161 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 11.85 | mm | 0.0474 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.58 | mm | 0.198 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 15.14 | mm | 0.0606 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.66 | mm | 0.231 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20120013996_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
