# Camera lens, 14 elements, 24.68 mm, f/1.43

- lens: US8416512B2/example-3
- source: US8416512B2
- example: Example 3 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.68
- f_number: 1.43
- half_field_deg: 41.82
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, imaging optical apparatus and
digital equipment". It has 14 elements and 2 aspheric surfaces. The focal length is 24.68 mm at
f/1.43, with a half field of 41.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.969 | 2.07 | 1.8061 / 33.27 | element 1 |
| 2 | 23.964 | 5.22 | air |  |
| 3 | 31.781 | 2.5 | 1.7725 / 49.36 | element 2 |
| 4 | 21.18 | 17.448 | air | asphere |
| 5 | -37.75 | 4.66 | 1.60311 / 60.69 | element 3 |
| 6 | -41.635 | 3 | air |  |
| 7 | 50.868 | 7.1 | 1.80518 / 25.46 | element 4 |
| 8 | -534.811 | 4.971 | air |  |
| 9 | -1096.936 | 1.6 | 1.497 / 81.61 | element 5 |
| 10 | 45.581 | 3.985 | air |  |
| 11 | 35.542 | 7.985 | 1.72916 / 54.67 | element 6 |
| 12 | -74.565 | 0.15 | air |  |
| 13 | -358.953 | 5 | 1.60625 / 63.71 | element 7 |
| 14 | -32.99 | 0.01 | 1.514 / 42.83 | element 8 |
| 15 | -32.99 | 1.1 | 1.6727 / 32.17 | element 9 |
| 16 | 69.897 | 4.126 | air |  |
| 17 | infinity | 6.229 | air | stop |
| 18 | -22.523 | 1.2 | 1.71736 / 29.5 | element 10 |
| 19 | 46.362 | 0.01 | 1.514 / 42.83 | element 11 |
| 20 | 46.362 | 5.093 | 1.7725 / 49.36 | element 12 |
| 21 | -54.645 | 1.088 | air | asphere |
| 22 | 214.22 | 6.496 | 1.59319 / 67.9 | element 13 |
| 23 | -30.894 | 0.15 | air |  |
| 24 | -49.484 | 3.845 | 1.6968 / 55.46 | element 14 |
| 25 | -30.653 | 37.86 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.5899 | 2.49784E-06 | -2.9453434E-08 | 2.5768918E-10 | -1.4009078E-12 | 4.3225532E-15 | -7.2151872E-18 | 4.9023334E-21 |
| 21 | 1.4546 | 1.8775703E-05 | 8.1063935E-09 | 5.2993933E-11 | -2.7772358E-13 | -1.7561293E-16 | 2.955239E-18 | -4.8207586E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.68 | mm | 0.0987 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 37.86 | mm | 0.151 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008416512_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d8 = 4.971, 4.145, 0.561.
