# Zoom lens, 18 elements, 22.08 mm, f/2.04

- lens: US8081392B2/example-3
- source: US8081392B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.08
- f_number: 2.04
- half_field_deg: 26.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corporation from the patent "Zoom lens". It has 18 elements and 4
aspheric surfaces. The focal length is 22.08 mm at f/2.04, with a half field of 26.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.815 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 388.432 | 2.63 | 1.84666 / 23.78 | element 1 |
| 2 | 116.328 | 0.19 | air |  |
| 3 | 120.478 | 6.23 | 1.7725 / 49.6 | element 2 |
| 4 | infinity | 0.2 | air |  |
| 5 | 55.418 | 6.31 | 1.7725 / 49.6 | element 3 |
| 6 | 106.616 | 9.28 | air |  |
| 7 | 58.092 | 2.01 | 1.883 / 40.76 | element 4 |
| 8 | 15.659 | 8.62 | air |  |
| 9 | 499.999 | 1.92 | 1.58253 / 59.32 | element 5, asphere |
| 10 | 31.329 | 6.88 | air | asphere |
| 11 | -22.54 | 1.62 | 1.48749 / 70.23 | element 6 |
| 12 | -34.382 | 0.15 | air |  |
| 13 | 109.408 | 4.13 | 1.84666 / 23.78 | element 7 |
| 14 | -52.304 | 6.2 | air |  |
| 15 | -53.386 | 1.61 | 1.62004 / 36.26 | element 8 |
| 16 | 90.446 | 0.15 | air |  |
| 17 | 74.131 | 2.68 | 1.7859 / 44.2 | element 9 |
| 18 | 577.522 | 11.81 | air |  |
| 19 | infinity | 1.7 | air | stop |
| 20 | 54.962 | 2.98 | 1.6398 / 34.46 | element 10 |
| 21 | 477.175 | 0.15 | air |  |
| 22 | 44.882 | 3.94 | 1.6228 / 57.05 | element 11 |
| 23 | -400.001 | 9.25 | air |  |
| 24 | -37.96 | 1.79 | 1.57501 / 41.5 | element 12 |
| 25 | -300 | 0.15 | air |  |
| 26 | 90.287 | 3.53 | 1.497 / 81.54 | element 13 |
| 27 | -67.879 | 0.29 | air |  |
| 28 | -1026.371 | 1.6 | 1.68893 / 31.08 | element 14 |
| 29 | 21.042 | 7.45 | 1.43875 / 94.93 | element 15 |
| 30 | -44.725 | 0.17 | air |  |
| 31 | -40.315 | 1.59 | 1.90366 / 31.31 | element 16 |
| 32 | -1452.783 | 0.15 | air |  |
| 33 | 45.448 | 7.46 | 1.4964 / 81.24 | element 17, asphere |
| 34 | -36.32 | 0.15 | air | asphere |
| 35 | -2245.818 | 2.9 | 1.63494 / 23.22 | element 18 |
| 36 | -56.553 | 41.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 2.33955E-05 | -1.46412E-07 | 5.37937E-10 | -1.32462E-12 |
| 10 | 0 | 7.38718E-06 | -1.66142E-07 | 3.75503E-10 | -1.27423E-12 |
| 33 | 0 | -1.05652E-05 | 6.57981E-10 | 4.92273E-11 | -8.47219E-14 |
| 34 | 0 | 4.57324E-06 | -1.30667E-08 | 5.78315E-11 | -9.06114E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.08 | mm | 0.0883 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 41.71 | mm | 0.167 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008081392_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The patent also prints the spaces of the other zoom positions: d6 = 17.36, 9.57; d14 = 41.76,
  46.6; d18 = 0.537, 0.033; d30 = 0.534, 0.054.
