# Camera lens, 16 elements, 36.3 mm, f/3.5

- lens: US4690513A/example-4
- source: US4690513A
- example: Example 4 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.3
- f_number: 3.5
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Wide angle high range zoom lens". It has 16
elements and one aspheric surface. The focal length is 36.3 mm at f/3.5, with a half field of 31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 271.05 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 58 | 7 | 1.6516 / 58.6 | element 2 |
| 3 | -169.66 | 0.1 | air |  |
| 4 | 43.51 | 4.3 | 1.6968 / 55.5 | element 3 |
| 5 | 135.45 | 0.69 | air |  |
| 6 | 90.9 | 1.2 | 1.883 / 40.8 | element 4 |
| 7 | 18.99 | 5.5 | air |  |
| 8 | -34.57 | 1 | 1.883 / 40.8 | element 5 |
| 9 | 82 | 1.65 | air |  |
| 10 | 47.23 | 4.36 | 1.84666 / 23.9 | element 6 |
| 11 | -36.75 | 0.87 | air |  |
| 12 | -25.35 | 1 | 1.7725 / 49.6 | element 7 |
| 13 | -90.17 | 23.35 | air |  |
| 14 | 37.74 | 3 | 1.48749 / 70.1 | element 8 |
| 15 | 269.82 | 0.1 | air |  |
| 16 | 37.17 | 3.2 | 1.617 / 62.8 | element 9 |
| 17 | 223.56 | 0.1 | air |  |
| 18 | 27.96 | 2.9 | 1.48749 / 70.1 | element 10 |
| 19 | 65.93 | 0.1 | air |  |
| 20 | 22.92 | 4.9 | 1.497 / 81.6 | element 11 |
| 21 | -120.94 | 6.67 | 1.834 / 37.2 | element 12 |
| 22 | 13.73 | 2.54 | air |  |
| 23 | 24.14 | 3.5 | 1.58267 / 46.4 | element 13 |
| 24 | -70.61 | 1 | 1.84666 / 23.9 | element 14 |
| 25 | -91.52 | 0.28 | air | asphere |
| 26 | infinity | 3.97 | air | stop |
| 27 | -31.42 | 1.2 | 1.762 / 40.1 | element 15 |
| 28 | -660.35 | 4.5 | 1.48749 / 70.1 | element 16 |
| 29 | -24.34 | 42.1249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 25 | 0 | 3.47542E-06 | -2.65147E-08 | -2.38004E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.3 | mm | 0.145 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004690513_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 36.02). A number in
  the table or the printed value may be misprinted, or it is rounded differently.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
