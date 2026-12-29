# Camera lens, 10 elements, 85 mm, f/1.24

- lens: US8773783B2/example-1
- source: US8773783B2
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 10 elements and one aspheric surface. The focal length is 85 mm at f/1.24.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.64.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.811 | 4.83 | 1.84666 / 23.8 | element 1 |
| 2 | 449.845 | 0.15 | air |  |
| 3 | 48.334 | 13.3 | 1.59522 / 67.7 | element 2, asphere |
| 4 | 129.402 | 0.15 | air |  |
| 5 | 44.37 | 15.42 | 1.59522 / 67.7 | element 3 |
| 6 | 294.068 | 0.88 | 1.76499 / 15 | element 4 |
| 7 | 1408.144 | 2.25 | 1.84666 / 23.8 | element 5 |
| 8 | 24.597 | 14.12 | air |  |
| 9 | infinity | 8.99 | air | stop |
| 10 | -27.489 | 3.84 | 1.76182 / 26.5 | element 6 |
| 11 | 132.719 | 10.5 | 1.91082 / 35.3 | element 7 |
| 12 | -43.321 | 0.15 | air |  |
| 13 | 253.916 | 3.58 | 1.90366 / 31.3 | element 8 |
| 14 | -97.609 | 0.99 | air |  |
| 15 | 198.461 | 1.54 | 1.65412 / 39.7 | element 9 |
| 16 | 62.998 | 3.52 | 1.72916 / 54.7 | element 10 |
| 17 | 763.404 | 38.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.80413E-09 | 2.51918E-11 | -4.18559E-14 | 3.29624E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 38.35 | mm | 0.153 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08773783-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the text prints this height.
