# Zoom lens, 9 elements, 12.48 to 30.72 mm, f/3.62 to 5.84

- lens: US20150097989A1/example-2
- source: US20150097989A1
- example: Example 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.48 to 30.72
- f_number: 3.62 to 5.84
- half_field_deg: 44.92 to 19.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "ZOOM LENS SYSTEM, INTERCHANGEABLE LENS
APPARATUS AND CAMERA SYSTEM". It has 9 elements and 6 aspheric surfaces. The focal length is 12.48
to 30.72 mm at f/3.62 to 5.84, with a half field of 44.92 to 19.14 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 12.48 | 3.62286 | 44.9235 | 18.2733 | 4.9675 | 4.6258 | 14.19915 |
| 2 | 19.5303 | 4.70493 | 29.9783 | 8.9425 | 8.6184 | 8.2758 | 14.1992 |
| 3 | 30.72 | 5.83562 | 19.1404 | 1.7736 | 16.0093 | 8.3258 | 14.19922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.114 | 0.8 | 1.90366 / 31.3 | element 1 |
| 2 | 9.322 | 5.15 | air |  |
| 3 | -100 | 0.65 | 1.80755 / 40.9 | element 2, asphere |
| 4 | 29.481 | 0.7 | air | asphere |
| 5 | 20.44 | 2 | 1.94595 / 18 | element 3 |
| 6 | 79.77 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 11.888 | 2 | 1.80755 / 40.9 | element 4, asphere |
| 9 | 130.072 | 2.92 | air | asphere |
| 10 | 97.993 | 0.6 | 1.90366 / 31.3 | element 5 |
| 11 | 7.452 | 0.01 | 1.56732 / 42.8 | element 6 |
| 12 | 7.452 | 2.8 | 1.59282 / 68.6 | element 7 |
| 13 | -16.348 | d13 | air |  |
| 14 | -35.245 | 0.8 | 1.5436 / 56 | element 8, asphere |
| 15 | 18.974 | d15 | air | asphere |
| 16 | 38.207 | 3.87 | 1.618 / 63.4 | element 9 |
| 17 | -38.207 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.4055E-04 | -1.58941E-06 | 6.43519E-09 | -1.87697E-11 | 0 |
| 4 | 0.586836 | 1.15112E-04 | -1.97769E-06 | 6.16703E-09 | -4.93618E-11 | 0 |
| 8 | 0 | 3.20964E-06 | 2.93568E-06 | -1.57598E-07 | 3.09974E-09 | 0 |
| 9 | 0 | 8.54042E-05 | 2.80481E-06 | -1.72924E-07 | 3.57409E-09 | 0 |
| 14 | 0 | -2.30192E-04 | 9.60767E-06 | -1.56985E-07 | 9.91907E-10 | 0 |
| 15 | 0 | -1.70128E-04 | 7.65291E-06 | -8.80044E-08 | -1.1946E-09 | 2.87826E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.48 | mm | 0.0499 | printed | the lens table of Example 2 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.19915 | mm | 0.0568 | printed | the lens table of Example 2 |
| f_2 | focal length | position 2 | 19.5303 | mm | 0.0781 | printed | the lens table of Example 2 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.1992 | mm | 0.0568 | printed | the lens table of Example 2 |
| f_3 | focal length | position 3 | 30.72 | mm | 0.123 | printed | the lens table of Example 2 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.19922 | mm | 0.0568 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20150097989_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
