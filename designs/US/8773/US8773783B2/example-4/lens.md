# Camera lens, 9 elements, 51.7 mm, f/1.41

- lens: US8773783B2/example-4
- source: US8773783B2
- example: Example 4 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.7
- f_number: 1.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 9 elements and one aspheric surface. The focal length is 51.7 mm at f/1.41.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.64.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.261 | 4.18 | 1.804 / 46.6 | element 1 |
| 2 | 149.853 | 0.27 | air |  |
| 3 | 33.837 | 5.56 | 1.59282 / 68.6 | element 2 |
| 4 | 68.85 | 2.53 | air |  |
| 5 | 68.154 | 2.04 | 1.69895 / 30.1 | element 3 |
| 6 | 22.44 | 1.89 | air |  |
| 7 | 34.639 | 0.69 | 1.75728 / 16.1 | element 4, asphere |
| 8 | 43.364 | 1.29 | 1.6668 / 33 | element 5 |
| 9 | 28.154 | 4.96 | air |  |
| 10 | infinity | 9.28 | air | stop |
| 11 | -15.623 | 1.46 | 1.80518 / 25.4 | element 6 |
| 12 | -166.75 | 7.09 | 1.83481 / 42.7 | element 7 |
| 13 | -24.619 | 0.15 | air |  |
| 14 | -75.475 | 2.61 | 1.883 / 40.8 | element 8 |
| 15 | -39.557 | 0.15 | air |  |
| 16 | 165.083 | 4.76 | 1.72916 / 54.7 | element 9 |
| 17 | -60.207 | 38.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.16382E-06 | 8.47733E-09 | -5.16134E-11 | 3.3618E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.7 | mm | 0.207 | printed | the lens table of Example 4 |
| bf | paraxial focus from the last surface of the table |  | 38.94 | mm | 0.156 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08773783-4.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the text prints this height.
