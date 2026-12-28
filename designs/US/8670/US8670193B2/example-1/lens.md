# Camera lens, 12 elements, 51.7 mm, f/1.45

- lens: US8670193B2/example-1
- source: US8670193B2
- example: Example 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.7
- f_number: 1.45
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus using
the same". It has 12 elements and one aspheric surface. The focal length is 51.7 mm at f/1.45, with
a half field of 22.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.8486 | 2.32 | 1.56883 / 56.36 | element 1 |
| 2 | 44.7577 | 21.39 | air |  |
| 3 | 88.1828 | 3.51 | 1.816 / 46.62 | element 2 |
| 4 | 1228.5981 | 2.4 | 1.5927 / 35.31 | element 3 |
| 5 | 236.3357 | 9.85 | air |  |
| 6 | 90.1801 | 5 | 1.7725 / 49.6 | element 4 |
| 7 | -1662.6736 | 0.15 | air |  |
| 8 | 36.0925 | 10.3 | 1.816 / 46.62 | element 5 |
| 9 | -813.5864 | 0.51 | air |  |
| 10 | -607.1973 | 2.2 | 1.72047 / 34.7 | element 6 |
| 11 | 25.8091 | 6.77 | air |  |
| 12 | infinity | 3.88 | air | stop |
| 13 | -46.7115 | 1.9 | 1.738 / 32.26 | element 7 |
| 14 | 34.467 | 1.59 | 1.62898 / 19.35 | element 8 |
| 15 | 51.2951 | 10.8 | 1.816 / 46.62 | element 9 |
| 16 | -33.8333 | 0.2 | air |  |
| 17 | -33.306 | 1.8 | 1.72047 / 34.7 | element 10 |
| 18 | 45.5544 | 7 | 1.816 / 46.62 | element 11 |
| 19 | -84.2793 | 0.15 | air |  |
| 20 | 191.2213 | 3.8 | 1.816 / 46.62 | element 12, asphere |
| 21 | -106.1784 | 42.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | -1.680935E-06 | 1.974577E-09 | -4.462444E-12 | -1.904203E-15 | 1.377903E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.7 | mm | 0.207 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 42.3 | mm | 0.169 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08670193-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
