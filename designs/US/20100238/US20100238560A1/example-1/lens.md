# Zoom lens, 18 elements, 16.48 to 33.94 mm, f/4.1

- lens: US20100238560A1/example-1
- source: US20100238560A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.94
- f_number: 4.1
- half_field_deg: 54 to 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "IMAGING LENS, OPTICAL APPARATUS EQUIPPED THEREWITH
AND METHOD FOR MANUFACTURING THE IMAGING LENS". It has 18 elements and 4 aspheric surfaces. The
focal length is 16.48 to 33.94 mm at f/4.1, with a half field of 54 to 31.5 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d22 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.1 | 54 | 28.97 | 3.26 | 12.46 | 38.6 |
| 2 | 24 | 4.1 | 42 | 11.94 | 6 | 5.96 | 50.93 |
| 3 | 33.94 | 4.1 | 31.5 | 2.09 | 8.5 | 1.21 | 67.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.361 | 3 | 1.7669 / 46.85 | element 1, asphere |
| 2 | 14.627 | 11.25 | air | asphere |
| 3 | -118.914 | 1.55 | 1.883 / 40.76 | element 2 |
| 4 | 261.338 | 2.85 | air |  |
| 5 | -57.268 | 1.5 | 1.883 / 40.76 | element 3 |
| 6 | 52.742 | 0.4 | 1.55389 / 38.09 | element 4 |
| 7 | 96.287 | 1.5 | air | asphere |
| 8 | 42.407 | 6.4 | 1.69895 / 30.13 | element 5 |
| 9 | -65.202 | d9 | air |  |
| 10 | 36.176 | 1.05 | 1.84666 / 23.78 | element 6 |
| 11 | 19.297 | 4.95 | 1.60342 / 38.01 | element 7 |
| 12 | -121.274 | 4.7 | air |  |
| 13 | 65.31 | 3.1 | 1.51823 / 58.93 | element 8 |
| 14 | -65.31 | d14 | air |  |
| 15 | infinity | 3.26 | air | stop |
| 16 | -137.621 | 2.1 | 1.70154 / 41.17 | element 9 |
| 17 | -31.799 | 1 | 1.883 / 40.76 | element 10 |
| 18 | 35.395 | 2.9 | air |  |
| 19 | -24.463 | 0.8 | 1.883 / 40.76 | element 11 |
| 20 | -40.108 | 0.15 | air |  |
| 21 | 75.282 | 2.7 | 1.84666 / 23.78 | element 12 |
| 22 | -61.234 | d22 | air |  |
| 23 | 29.863 | 8 | 1.49782 / 82.51 | element 13 |
| 24 | -43.301 | 1.1 | 1.834 / 37.16 | element 14 |
| 25 | 75.908 | 5.95 | 1.49782 / 82.51 | element 15 |
| 26 | -47.092 | 0.15 | air |  |
| 27 | 39.817 | 1.1 | 1.883 / 40.76 | element 16 |
| 28 | 20.5 | 12.15 | 1.48749 / 70.41 | element 17 |
| 29 | -40.025 | 1.6 | 1.8061 / 40.77 | element 18 |
| 30 | -72.448 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -8.262E-06 | 1.472E-08 | -1.057E-11 | 7.575E-15 | -2.361E-18 |
| 2 | -0.983 | -6.389E-06 | -3.01E-08 | 8.699E-11 | 0 | 0 |
| 7 | 7.352 | 1.862E-05 | 1.672E-08 | -3.678E-11 | 0 | 0 |
| 30 | 11.401 | 1.208E-05 | 1.539E-08 | -2.918E-11 | 1.594E-13 | 4.038E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.6 | mm | 0.154 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.93 | mm | 0.204 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 33.94 | mm | 0.136 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.55 | mm | 0.27 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20100238560_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
