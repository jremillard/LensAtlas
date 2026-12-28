# Zoom lens, 21 elements, 72.097 to 193.973 mm, f/4.15 to 4.13

- lens: US20150226945A1/table-1
- source: US20150226945A1
- example: Table 1 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.097 to 193.973
- f_number: 4.15 to 4.13
- half_field_deg: 16.9 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "ZOOM LENS AND OPTICAL APPARATUS". It has 21 elements and 3 aspheric
surfaces. The focal length is 72.097 to 193.973 mm at f/4.15 to 4.13, with a half field of 16.9 to
6.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d25 | d28 | d37 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.0974 | 4.1474 | 16.8996 | 1.5 | 24.0067 | 16.461 | 4.5426 | 7.0924 | 42.1153 |
| 2 | 122.948 | 4.0559 | 9.8143 | 22.9023 | 16.6654 | 2.4 | 2.4692 | 9.1658 | 42.0209 |
| 3 | 193.9726 | 4.1269 | 6.168 | 32.3677 | 1.1 | 8.5 | 2.8188 | 8.8162 | 42.0727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.5064 | 2 | 1.92286 / 20.9 | element 1 |
| 2 | 69.0334 | 7.48 | 1.497 / 81.6 | element 2 |
| 3 | -2244.1403 | 0.15 | air |  |
| 4 | 52.6438 | 7.5 | 1.437 / 95.1 | element 3 |
| 5 | 365.7737 | d5 | air |  |
| 6 | -1884.0133 | 1.4 | 1.91082 / 35.3 | element 4 |
| 7 | 29.0818 | 5.4 | air |  |
| 8 | -108.3065 | 1.3 | 1.48749 / 70.4 | element 5 |
| 9 | 32.1946 | 4.08 | 1.92286 / 20.9 | element 6 |
| 10 | -6726.9797 | 2.25 | air |  |
| 11 | -52.32 | 1.4 | 1.90366 / 31.3 | element 7 |
| 12 | -231.82473 | d12 | air |  |
| 13 | 466.4764 | 2.61 | 1.74077 / 27.8 | element 8 |
| 14 | -122.284 | 0.1 | air |  |
| 15 | 74.9842 | 1.5 | 1.92286 / 20.9 | element 9 |
| 16 | 40.5456 | 3.8 | 1.60311 / 60.7 | element 10 |
| 17 | -1213.0433 | d17 | air |  |
| 18 | 118.4694 | 3 | 1.6935 / 53.2 | element 11, asphere |
| 19 | -157.7341 | 0.15 | air |  |
| 20 | 33.01776 | 3.25 | 1.497 / 81.6 | element 12 |
| 21 | 128.9784 | 1.2 | 1.8061 / 33.3 | element 13 |
| 22 | 35.3852 | 3.7 | air |  |
| 23 | infinity | 10.13 | air | stop |
| 24 | 72.40901 | 4 | 1.48749 / 70.4 | element 14 |
| 25 | -49.53014 | d25 | air |  |
| 26 | 104.08225 | 2.38 | 1.84666 / 23.8 | element 15 |
| 27 | -85.38323 | 0.8 | 1.76802 / 49.2 | element 16 |
| 28 | 25.0888 | d28 | air | asphere |
| 29 | 31.01012 | 4.58 | 1.51633 / 64.1 | element 17, asphere |
| 30 | -42.29211 | 1 | 1.92286 / 20.9 | element 18 |
| 31 | -75.11155 | 3 | air |  |
| 32 | 85.72552 | 1.7 | 1.618 / 63.4 | element 19 |
| 33 | 38.56 | 5.32 | air |  |
| 34 | -35.34173 | 2.49 | 1.78472 / 25.7 | element 20 |
| 35 | -26.5815 | 4.3 | air |  |
| 36 | -28.77171 | 1.5 | 1.883 / 40.8 | element 21 |
| 37 | -77.31388 | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -2.96279E-06 | -8.22788E-10 | 2.42576E-14 | 0 |
| 28 | 0 | -1.26926E-06 | -3.93738E-09 | 8.82062E-12 | -2.02847E-14 |
| 29 | 0 | -9.2516E-07 | 3.36839E-10 | -2.5363E-11 | 9.61516E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.0974 | mm | 0.288 | printed | the lens table of Table 1 |
| f_2 | focal length | position 2 | 122.948 | mm | 0.492 | printed | the lens table of Table 1 |
| f_3 | focal length | position 3 | 193.9726 | mm | 0.776 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20150226945_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
