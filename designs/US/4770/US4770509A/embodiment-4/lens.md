# Zoom lens, 8 elements, 36 to 68 mm, f/3.3 to 4.6

- lens: US4770509A/embodiment-4
- source: US4770509A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.3 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens comprising two groups of lenses". It
has 8 elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.3 to 4.6. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 1.55 behind surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.3 | not given | 23.536 | 45.4462 |
| 2 | 50 | not given | not given | 9.925 | 55.2453 |
| 3 | 68 | 4.6 | not given | 0.66 | 67.8444 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.177 | 1.7 | 1.72 / 50.28 | element 1 |
| 2 | 16.693 | 7.4 | air |  |
| 3 | -113.68 | 1.2 | 1.72 / 50.28 | element 2 |
| 4 | 49.947 | 0.4 | air |  |
| 5 | 28.363 | 3.6 | 1.75692 / 31.7 | element 3 |
| 6 | 130.697 | d6 | air |  |
| 7 | 60.918 | 2.5 | 1.62041 / 60.29 | element 4 |
| 8 | -66.782 | 0.1 | air |  |
| 9 | 18.801 | 4.1 | 1.6516 / 58.54 | element 5 |
| 10 | -174.777 | 1.1 | 1.65128 / 38.2 | element 6 |
| 11 | 45.733 | 3.1 | air |  |
| 12 | -70.642 | 2.8 | 1.72825 / 28.34 | element 7 |
| 13 | 19.17 | 2.4 | air |  |
| 14 | 90.708 | 2.6 | 1.62004 / 36.35 | element 8 |
| 15 | -26.355 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | the lens table of Embodiment 4 |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | the lens table of Embodiment 4 |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004770509_Example04P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
