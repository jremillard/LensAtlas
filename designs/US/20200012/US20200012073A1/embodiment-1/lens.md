# Camera lens, 14 elements, 86.53 mm, f/1.24

- lens: US20200012073A1/embodiment-1
- source: US20200012073A1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.53
- f_number: 1.24
- half_field_deg: 14.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "OPTICAL SYSTEM AND IMAGE PICKUP APPARATUS". It has 14 elements and
one aspheric surface. The focal length is 86.53 mm at f/1.24, with a half field of 14.04 degrees.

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
- Half field: 14.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.655 | 15.57 | 1.618 / 63.4 | element 1 |
| 2 | -149.456 | 3 | 1.72047 / 34.7 | element 2 |
| 3 | 112.469 | 14.36 | air |  |
| 4 | 67.332 | 5.75 | 1.92286 / 20.9 | element 3 |
| 5 | 141.236 | 0.3 | air |  |
| 6 | 39.868 | 11.43 | 1.497 / 81.5 | element 4 |
| 7 | 200.86 | 6.51 | air |  |
| 8 | 75.484 | 2.5 | 1.85478 / 24.8 | element 5, asphere |
| 9 | 27.701 | 10.68 | air |  |
| 10 | infinity | 4.51 | air | stop |
| 11 | -85.831 | 1.5 | 1.85478 / 24.8 | element 6 |
| 12 | 33.313 | 9.5 | 1.883 / 40.8 | element 7 |
| 13 | -68.563 | 2.28 | air |  |
| 14 | -48.43 | 1.7 | 1.54072 / 47.2 | element 8 |
| 15 | 58.169 | 1 | 1.60401 / 20.8 | element 9 |
| 16 | 77.751 | 6.95 | 1.95375 / 32.3 | element 10 |
| 17 | -77.751 | 1.64 | air |  |
| 18 | 204.839 | 7 | 1.95375 / 32.3 | element 11 |
| 19 | -48.06 | 2.2 | 1.62004 / 36.3 | element 12 |
| 20 | 97.164 | 5.4 | air |  |
| 21 | -52.101 | 1.65 | 1.68893 / 31.1 | element 13 |
| 22 | 237.864 | 0.15 | air |  |
| 23 | 97.826 | 4 | 1.90043 / 37.4 | element 14 |
| 24 | -370.202 | 14.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.2875E-06 | -2.1286E-10 | 2.6709E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.53 | mm | 0.346 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 14.91 | mm | 0.0596 | printed | the lens table of Embodiment 1 |
| ih | image height of the chief ray, magnitude | 14.04 deg | 21.64 | mm | 0.433 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20200012073_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
