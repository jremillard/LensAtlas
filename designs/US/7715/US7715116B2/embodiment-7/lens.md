# Telephoto lens, 8 elements, 291 mm, f/4.1

- lens: US7715116B2/embodiment-7
- source: US7715116B2
- example: Embodiment 7 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 291
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.25

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 291 mm at f/4.1, with a half field of 4.2 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 3.5 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 291 | 4.1 | 4.2 | infinity | 0 | 7 | 56.96 |
| 2 | not given | not given | not given | 14596 | -0.02 | 7.86 | 56.1 |
| 3 | not given | not given | not given | 1172 | -0.25 | 18.29 | 45.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.383 | 8 | 1.48749 / 70.2 | element 1 |
| 2 | 2212.492 | 0.5 | air |  |
| 3 | 84.98 | 12.52 | 1.43875 / 95 | element 2 |
| 4 | -334.381 | 2.23 | air |  |
| 5 | -375.882 | 5 | 1.8 / 44.1 | element 3 |
| 6 | 342.663 | 54.85 | air |  |
| 7 | 44.773 | 2.3 | 1.79952 / 41.3 | element 4 |
| 8 | 28.743 | 9.32 | 1.497 / 81.6 | element 5 |
| 9 | 577.155 | d9 | air |  |
| 10 | 240.82 | 6.3 | 1.80518 / 25.4 | element 6 |
| 11 | -70.504 | 2.8 | 1.7426 / 44.4 | element 7 |
| 12 | 32.934 | d12 | air |  |
| 13 | -44.149 | 3.5 | 1.69883 / 29.6 | element 8 |
| 14 | -38.307 | 56.93 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 291 | mm | 1.16 | printed | the lens table of Embodiment 7 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007715116_Example07P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent has the diaphragm 3.500 in front of surface 10.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
