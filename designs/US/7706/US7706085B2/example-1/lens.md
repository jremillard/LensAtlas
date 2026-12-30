# Camera lens, 5 elements, 25.38 mm, f/2.9

- lens: US7706085B2/example-1
- source: US7706085B2
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.38
- f_number: 2.9
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system and imaging apparatus
comprising the same". It has 5 elements and 2 aspheric surfaces. The focal length is 25.38 mm at
f/2.9, with a half field of 24.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.064 | 2.8 | 1.8061 / 33.27 | element 1 |
| 2 | 36.465 | 0.13 | air |  |
| 3 | 16.356 | 0.95 | 1.6968 / 55.53 | element 2 |
| 4 | 7.966 | 5.57 | air |  |
| 5 | infinity | 7.7 | air | stop |
| 6 | -10.584 | 0.83 | 1.7552 / 27.51 | element 3 |
| 7 | 84.666 | 3.36 | 1.6968 / 55.53 | element 4 |
| 8 | -16.611 | 0.15 | air |  |
| 9 | 670.61 | 4.2 | 1.7425 / 49.3 | element 5, asphere |
| 10 | -13.77 | 29.75 | air | asphere |
| 11 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 12 | infinity | 1.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -999.0134 | -1.752E-05 | 5.9396E-08 | -1.9307E-09 | 1.1985E-12 |
| 10 | -0.4098 | 3.1377E-06 | 2.1734E-08 | -5.7979E-10 | -1.2876E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.38 | mm | 0.102 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.06 | mm | 0.0127 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 10, K. The table gives 0.4098, and this file uses -0.4098 (another
  sign). Of all changes of one number it makes the picture sharpest: the blur on the axis is more
  than 100 times smaller, and over the field more than 100 times.
- A program found the lens in the text of the patent with the help of the Zemax file
  `US007706085_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The conic number of surface 10 is printed as 0.4098; the Zemax file has another sign or value.
