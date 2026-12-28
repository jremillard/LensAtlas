# Camera lens, 6 elements, 35 mm, f/2.8

- lens: US8970966B2/example-3
- source: US8970966B2
- example: Example 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.8
- half_field_deg: 31.72
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 35 mm at f/2.8, with a
half field of 31.72 degrees.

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
- Half field: 31.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.11 | 2.71 | 1.816 / 46.6 | element 1 |
| 2 | 64.75 | 1.2 | 1.48749 / 70.2 | element 2 |
| 3 | 8.834 | 1.58 | air | asphere |
| 4 | 10.683 | 5.01 | 1.51823 / 58.9 | element 3 |
| 5 | 49.751 | 2.23 | air |  |
| 6 | infinity | 4.32 | air | stop |
| 7 | -10.553 | 2.22 | 1.84666 / 23.8 | element 4 |
| 8 | -31.837 | 1.82 | 1.7725 / 49.6 | element 5 |
| 9 | -19.871 | 0.35 | air |  |
| 10 | -127.701 | 3.57 | 1.7725 / 49.6 | element 6 |
| 11 | -14.96 | 38.01 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -9.3583E-05 | 2.6056E-06 | -1.2162E-07 | 1.9474E-09 | -1.5434E-11 |
| 11 | 0 | 4.2878E-05 | -7.3591E-07 | 2.1396E-08 | -2.498E-10 | 1.1415E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 38.01 | mm | 0.152 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08970966-3.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
