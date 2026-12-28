# Fisheye lens, 9 elements, 10 mm, f/2.8

- lens: US7554753B2/embodiment-1
- source: US7554753B2
- example: Embodiment 1 in text.md
- type: fisheye lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Nikon Corporation from the patent "Fish-eye lens and imaging device". It has 9
elements and one aspheric surface. The focal length is 10 mm at f/2.8, with a half field of 90
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.23704 | 2.77778 | 1.5168 / 64.103 | element 1, asphere |
| 2 | 12.2218 | 4.27778 | air |  |
| 3 | 25.90845 | 1.75926 | 1.5168 / 64.103 | element 2 |
| 4 | 6.49838 | 2.42593 | air |  |
| 5 | 29.40826 | 1.85185 | 1.620409 / 60.14 | element 3 |
| 6 | 5.03538 | 2.77778 | 1.6727 / 32.17 | element 4 |
| 7 | 11.16088 | 1.2963 | air |  |
| 8 | infinity | 0.37037 | air | stop |
| 9 | 38.92748 | 5.46296 | 1.603001 / 65.416 | element 5 |
| 10 | -10.38628 | 1.85185 | air |  |
| 11 | -66.43942 | 3.7037 | 1.744 / 45.001 | element 6 |
| 12 | -16.66667 | 1.85185 | 1.7552 / 27.613 | element 7 |
| 13 | 16.04655 | 9.62963 | 1.60311 / 60.645 | element 8 |
| 14 | -14.98036 | 0.37037 | air |  |
| 15 | 16.05721 | 11.11111 | 1.5168 / 64.103 | element 9 |
| 16 | 65.29879 | 4 | air |  |
| 17 | infinity | 4.3694 | 1.5168 / 64.103 |  |
| 18 | infinity | 2.67944 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.78755E-05 | -4.60162E-07 | 1.48948E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 2.67944 | mm | 0.0107 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07554753-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
