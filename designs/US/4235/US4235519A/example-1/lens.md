# Camera lens, 10 elements, 100 mm, f/2

- lens: US4235519A/example-1
- source: US4235519A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Compact retrofocus type wide angle
objective". It has 10 elements with spherical surfaces only. The focal length is 100 mm at f/2, with
a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.127 | 5.07 | 1.60729 / 59.4 | element 1 |
| 2 | 45.992 | 12.54 | air |  |
| 3 | 97.715 | 10.21 | 1.72 / 50.2 | element 2 |
| 4 | 369.75 | 7.62 | air |  |
| 5 | -856.45 | 3.38 | 1.54869 / 45.6 | element 3 |
| 6 | 71.127 | 17.65 | air |  |
| 7 | 132.11 | 7.72 | 1.7725 / 49.6 | element 4 |
| 8 | 9675.6 | 0.56 | air |  |
| 9 | 219.29 | 16.88 | 1.8061 / 40.9 | element 5, stop |
| 10 | -56.941 | 4.44 | 1.59551 / 39.2 | element 6 |
| 11 | -608.61 | 19.38 | air |  |
| 12 | -88.811 | 7.8 | 1.72825 / 28.5 | element 7 |
| 13 | 151.61 | 4.2 | air |  |
| 14 | -236.92 | 2.82 | 1.80518 / 25.4 | element 8 |
| 15 | 524.56 | 10.42 | 1.7725 / 49.6 | element 9 |
| 16 | -72.31 | 0.56 | air |  |
| 17 | 1536.1 | 7.76 | 1.7725 / 49.6 | element 10 |
| 18 | -130.13 | 102.74 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 102.74 | mm | 0.411 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04235519-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 14: 1.80518 here, 1.72828 there.
