# Camera lens, 8 elements, 23.28 mm, f/1.85

- lens: US20130033768A1/embodiment-2
- source: US20130033768A1
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.28
- f_number: 1.85
- half_field_deg: 30.86
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "IMAGING LENS AND IMAGING APPARATUS". It has 8
elements and 3 aspheric surfaces. The focal length is 23.28 mm at f/1.85, with a half field of 30.86
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.254 | 1 | 1.487 / 70.44 | element 1 |
| 2 | 13.715 | 5.495 | air |  |
| 3 | 25.387 | 1 | 1.589 / 61.25 | element 2 |
| 4 | 14.61 | 3 | air | asphere |
| 5 | 18.86 | 4.197 | 1.835 / 42.72 | element 3 |
| 6 | 1119.73 | 9.292 | air |  |
| 7 | infinity | 4.238 | air | stop |
| 8 | -11.656 | 1 | 1.755 / 27.53 | element 4 |
| 9 | 45.55 | 4.655 | 1.618 / 63.4 | element 5 |
| 10 | -16.688 | 0.4 | air |  |
| 11 | 31.808 | 5 | 1.801 / 45.45 | element 6, asphere |
| 12 | -26.041 | 1.005 | air | asphere |
| 13 | 138.976 | 1 | 1.697 / 55.46 | element 7 |
| 14 | 20.701 | 7.603 | air |  |
| 15 | 344.293 | 3.74 | 1.618 / 63.4 | element 8 |
| 16 | -33.618 | 22.374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.65895E-05 | -2.02766E-07 | 1.66758E-10 | -6.21785E-12 |
| 11 | 0 | -1.28119E-05 | 2.85341E-08 | 0 | 0 |
| 12 | 0 | 2.49503E-05 | -3.18958E-08 | 2.80615E-10 | -6.64956E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.28 | mm | 0.0931 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 22.374 | mm | 0.0895 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20130033768_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d12 = 1.005, 5.133; d14 = 7.603, 3.474.
