# Camera lens, 7 elements, 16.12 mm, f/2.47

- lens: US20130057972A1/embodiment-3
- source: US20130057972A1
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.12
- f_number: 2.47
- half_field_deg: 44.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "SINGLE FOCUS LENS SYSTEM AND
PHOTOGRAPHING APPARATUS INCLUDING THE SAME". It has 7 elements and 2 aspheric surfaces. The focal
length is 16.12 mm at f/2.47, with a half field of 44.18 degrees.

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
- Half field: 44.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.94 | 1.3 | 1.48749 / 70.4 | element 1 |
| 2 | 8.384 | 2.63 | air |  |
| 3 | 15.254 | 1.2 | 1.58313 / 59 | element 2 |
| 4 | 8.078 | 2.14 | air | asphere |
| 5 | 30.486 | 1.2 | 1.64769 / 33.8 | element 3 |
| 6 | 11.391 | 2.75 | 1.834 / 37.3 | element 4 |
| 7 | 82.868 | 3.62 | air |  |
| 8 | infinity | 3.76 | air | stop |
| 9 | 27.329 | 3.1 | 1.755 / 52.3 | element 5 |
| 10 | -18.109 | 2.34 | air |  |
| 11 | -29.051 | 0.9 | 1.84666 / 23.8 | element 6 |
| 12 | 29.051 | 0.67 | air |  |
| 13 | 102.394 | 2.84 | 1.75501 / 51.2 | element 7 |
| 14 | -16.783 | 19.12 | air | asphere |
| 15 | infinity | 2.92 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | 1.73E-04 | 1.35E-06 | -9.33E-09 |
| 14 | -1 | 4.47E-05 | 1.57E-07 | 5.89E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.12 | mm | 0.0645 | printed | the lens table of Embodiment 3 |
| bf | paraxial focus from the last surface of the table |  | 0.52 | mm | 0.00806 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20130057972_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.530596). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
