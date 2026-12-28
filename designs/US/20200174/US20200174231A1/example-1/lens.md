# Camera lens, 11 elements, 44.69 mm, f/2.88

- lens: US20200174231A1/example-1
- source: US20200174231A1
- example: Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.69
- f_number: 2.88
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "IMAGING LENS AND IMAGING APPARATUS". It has
11 elements and 2 aspheric surfaces. The focal length is 44.69 mm at f/2.88, with a half field of
33.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 435.40597 | 1.5 | 1.56732 / 42.82 | element 1 |
| 2 | 23.79676 | 6.08 | air |  |
| 3 | 110.98748 | 1.3 | 1.48749 / 70.44 | element 2 |
| 4 | 34.22014 | 2.5 | air |  |
| 5 | 35.40258 | 4.38 | 1.83481 / 42.72 | element 3 |
| 6 | 100.9749 | 6.8 | air |  |
| 7 | 27.48194 | 6.75 | 1.6516 / 58.55 | element 4 |
| 8 | -99.97934 | 3.08 | air |  |
| 9 | -88.16734 | 8.15 | 1.497 / 81.61 | element 5 |
| 10 | -15.765 | 0.91 | 1.51742 / 52.43 | element 6 |
| 11 | -108.42504 | 4.74 | air |  |
| 12 | infinity | 9.3 | air | stop |
| 13 | -14.84708 | 0.9 | 1.69895 / 30.05 | element 7 |
| 14 | 152.32 | 6.01 | 1.497 / 81.61 | element 8 |
| 15 | -25.00776 | 0.15 | air |  |
| 16 | 117.41651 | 8.5 | 1.854 / 40.38 | element 9, asphere |
| 17 | -31.18464 | 1.89 | air | asphere |
| 18 | -49.99927 | 3.03 | 1.85026 / 32.27 | element 10 |
| 19 | -36.429 | 1.41 | 1.58144 / 40.75 | element 11 |
| 20 | infinity | 25 | air |  |
| 21 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 22 | infinity | 4.617 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 16 | 0 | 2.5111094E-06 | -8.1916033E-07 | 3.0328098E-08 | 4.4686427E-09 | -2.4426688E-10 | -1.0799226E-11 | 6.563773E-13 |
| 17 | 0 | 1.0876283E-05 | -1.3848879E-06 | 1.6586534E-07 | -7.3663085E-09 | -3.4202876E-10 | 5.5683892E-11 | -1.3869137E-12 |

| surface | A11 | A12 |
|---|---|---|
| 16 | 1.3638985E-14 | -5.6762959E-16 |
| 17 | -7.6139587E-14 | 3.4342285E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.69 | mm | 0.179 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 4.617 | mm | 0.0223 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20200174231_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
