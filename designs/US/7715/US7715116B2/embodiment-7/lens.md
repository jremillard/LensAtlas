# Telephoto lens, 8 elements, 292.2 mm, f/4.1

- lens: US7715116B2/embodiment-7
- source: US7715116B2
- example: Embodiment 7 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.2
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 292.2 mm at f/4.1, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 3.5 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane at the printed distance, the last thickness.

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
| 9 | 577.155 | 7 | air |  |
| 10 | 240.82 | 6.3 | 1.80518 / 25.4 | element 6 |
| 11 | -70.504 | 2.8 | 1.7426 / 44.4 | element 7 |
| 12 | 32.934 | 56.96 | air |  |
| 13 | -44.149 | 3.5 | 1.69883 / 29.6 | element 8 |
| 14 | -38.307 | 56.93 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.2 | mm | 1.17 | printed | the lens table of Embodiment 7 |
| bf | paraxial focus from the last surface of the table |  | 56.93 | mm | 0.228 | printed | the lens table of Embodiment 7 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007715116_Example07P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 290.991). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
