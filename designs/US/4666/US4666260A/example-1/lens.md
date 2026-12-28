# Telephoto lens, 10 elements, 200 mm, f/1

- lens: US4666260A/example-1
- source: US4666260A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 1
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto macro lens
system". It has 10 elements with spherical surfaces only. The focal length is 200 mm at f/1, with a
half field of 6.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 13. The lens table prints only the whole space. The Zemax file has the
  stop 4.8 behind surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.7 | 4.5 | 1.48749 / 70.1 | element 1 |
| 2 | 214.834 | 0.5 | air |  |
| 3 | 56.079 | 9.96 | 1.497 / 81.6 | element 2 |
| 4 | -2002.939 | 0.5 | air |  |
| 5 | 42.778 | 7.32 | 1.497 / 81.6 | element 3 |
| 6 | 100.598 | 2.82 | air |  |
| 7 | 181.169 | 2.8 | 1.6134 / 43.8 | element 4 |
| 8 | 31.143 | 12.41 | air |  |
| 9 | -59.122 | 2.5 | 1.61293 / 37 | element 5 |
| 10 | -389.821 | 3.68 | 1.6968 / 55.5 | element 6 |
| 11 | -98.827 | 0.2 | air |  |
| 12 | 147.652 | 4.59 | 1.734 / 51.5 | element 7 |
| 13 | -226.517 | 7.53 | air |  |
| 14 | -167.918 | 2.5 | 1.80518 / 25.4 | element 8 |
| 15 | -77.836 | 0.7 | air |  |
| 16 | -95.674 | 5.5 | 1.713 / 53.8 | element 9 |
| 17 | 54.994 | 39.83 | air |  |
| 18 | 95.94 | 4.3 | 1.51633 / 64.1 | element 10 |
| 19 | -321.938 | 76.8665 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004666260_Example01P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: radius of surface 8: 31.143 here, 31.14 there; radius of
  surface 17: 54.994 here, 54.99 there.
