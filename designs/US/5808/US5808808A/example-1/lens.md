# Wide-angle lens, 5 elements, 16.085 mm, f/2.87

- lens: US5808808A/example-1
- source: US5808808A
- example: Example 1 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.085
- f_number: 2.87
- half_field_deg: 53.37
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 16.085 mm at f/2.87, with a half field of
53.37 degrees.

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
- Half field: 53.37 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.047 | 3.873 | 1.6968 / 55.53 | element 1, asphere |
| 2 | 14.3899 | 12.46 | air | asphere |
| 3 | 108.0948 | 3.538 | 1.84666 / 23.78 | element 2 |
| 4 | -653.5641 | 16.87 | air |  |
| 5 | infinity | 0.015 | air | stop |
| 6 | 12.605 | 1 | 1.80518 / 25.43 | element 3 |
| 7 | 7.5285 | 7.877 | 1.6968 / 55.53 | element 4 |
| 8 | -63.6768 | 10.366 | air | asphere |
| 9 | -7.9374 | 2 | 1.6223 / 53.2 | element 5 |
| 10 | -13.4209 | 7.0151 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.0558E-05 | -6.9483E-08 | 4.7957E-11 | -1.9606E-15 |
| 2 | 0 | 5.1365E-05 | 2.0701E-08 | 2.7987E-10 | -8.3838E-13 |
| 8 | 0 | 6.4243E-05 | -1.3275E-06 | 6.7514E-08 | -1.4021E-09 |
| 10 | 0 | 5.6429E-05 | 4.3681E-07 | -1.2163E-09 | 2.02E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.0848 | mm | 0.0643 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05808808-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 1: 42.047 here, 42.0407 there; thickness
  of surface 2: 12.46 here, 12.144 there; thickness of surface 8: 10.366 here, 10.416 there.
