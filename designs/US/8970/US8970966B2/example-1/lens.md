# Camera lens, 6 elements, 45 mm, f/2.8

- lens: US8970966B2/example-1
- source: US8970966B2
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- f_number: 2.8
- half_field_deg: 25.68
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 6 elements and one aspheric surface. The focal length is 45 mm at f/2.8, with a
half field of 25.68 degrees.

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
- Half field: 25.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.432 | 3.44 | 1.83481 / 42.7 | element 1 |
| 2 | 209.304 | 1.2 | 1.62004 / 36.3 | element 2 |
| 3 | 12.815 | 0.44 | air |  |
| 4 | 14.204 | 2.39 | 1.83481 / 42.7 | element 3 |
| 5 | 17.605 | 2.83 | air |  |
| 6 | infinity | 3.35 | air | stop |
| 7 | -14.284 | 1 | 1.72825 / 28.5 | element 4 |
| 8 | 456.136 | 2.28 | 1.83481 / 42.7 | element 5 |
| 9 | -29.737 | 0.32 | air |  |
| 10 | -105.914 | 2.75 | 1.83481 / 42.7 | element 6 |
| 11 | -20.244 | 37.99 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | 1.1494E-05 | -4.619E-08 | 1.2748E-09 | -2.1883E-11 | 1.4551E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 37.99 | mm | 0.152 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08970966-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
