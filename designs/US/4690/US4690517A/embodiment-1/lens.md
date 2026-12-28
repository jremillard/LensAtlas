# Wide-angle lens, 12 elements, 100 mm, f/2.8

- lens: US4690517A/embodiment-1
- source: US4690517A
- example: Embodiment 1 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nippon Kogaku K. K. from the patent "Retrofocus type wide angle lens". It has
12 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 14. The lens table prints only the whole space. The Zemax file has the
  stop 2.2 behind surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.441 | 27.481 | 1.62041 / 60.4 | element 1 |
| 2 | 496.499 | 0.491 | air |  |
| 3 | 135.475 | 6.87 | 1.7847 / 26.1 | element 2 |
| 4 | 54.154 | 19.629 | air |  |
| 5 | 95.25 | 5.889 | 1.713 / 54 | element 3 |
| 6 | 50.692 | 18.648 | air |  |
| 7 | 375.014 | 15.703 | 1.7552 / 27.6 | element 4 |
| 8 | -147.513 | 6.379 | 1.77279 / 49.4 | element 5 |
| 9 | 58.69 | 24.536 | 1.62588 / 35.6 | element 6 |
| 10 | infinity | 0.491 | air |  |
| 11 | 161.67 | 16.194 | 1.6727 / 32.2 | element 7 |
| 12 | -462.413 | 7.852 | air |  |
| 13 | -441.788 | 15.703 | 1.58267 / 46.5 | element 8 |
| 14 | -80.115 | 16.194 | air |  |
| 15 | -112.362 | 22.083 | 1.77279 / 49.4 | element 9 |
| 16 | -69.443 | 5.398 | 1.7847 / 26.1 | element 10 |
| 17 | 264.223 | 4.034 | air |  |
| 18 | -389.78 | 10.796 | 1.62041 / 60.4 | element 11 |
| 19 | -85.215 | 0.491 | air |  |
| 20 | 472.174 | 13.74 | 1.62041 / 60.4 | element 12 |
| 21 | -153.303 | 186.3 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 186.3 | mm | 0.745 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004690517_Example01P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file is 0.2 times as large as the lens in the patent.
