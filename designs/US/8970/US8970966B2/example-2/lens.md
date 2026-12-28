# Camera lens, 6 elements, 39 mm, f/2.8

- lens: US8970966B2/example-2
- source: US8970966B2
- example: Example 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 2.8
- half_field_deg: 29.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 6 elements and one aspheric surface. The focal length is 39 mm at f/2.8, with a
half field of 29.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.185 | 3.07 | 1.83481 / 42.7 | element 1 |
| 2 | -93.918 | 1.2 | 1.53172 / 48.8 | element 2 |
| 3 | 13.191 | 2.2 | air |  |
| 4 | 15.211 | 2.01 | 1.6968 / 55.5 | element 3 |
| 5 | 28.38 | 2.33 | air |  |
| 6 | infinity | 5.12 | air | stop |
| 7 | -11.637 | 1 | 1.69895 / 30.1 | element 4 |
| 8 | 132.356 | 3.35 | 1.83481 / 42.7 | element 5 |
| 9 | -18.087 | 0.15 | air |  |
| 10 | -39.511 | 3.08 | 1.58313 / 59.4 | element 6, asphere |
| 11 | -15.371 | 39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -3.4255E-05 | 4.6012E-08 | -2.0635E-09 | 1.3485E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | the lens table of Example 2 |
| ih | image height of the chief ray, magnitude | 29.02 deg | 21.64 | mm | 0.433 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008970966_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The site has the same lens a second time: `US08970966-2.zmx`.
