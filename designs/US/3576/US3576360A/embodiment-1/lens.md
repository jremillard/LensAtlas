# Camera lens, 9 elements, 100 mm, f/1.4

- lens: US3576360A/embodiment-1
- source: US3576360A
- example: Embodiment 1, page 6 of the PDF
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K., from the patent "WIDE ANGLE PHOTOGRAPHIC OBJECTIVE OF LARGE
APERTURE RATIO". It has 9 elements with spherical surfaces only. The focal length is 100 mm at
f/1.4, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 3.839 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.722 | 5.833 | 1.56883 / 56 | element 1 |
| 2 | 71.111 | 12.222 | air |  |
| 3 | 138.889 | 5.833 | 1.54814 / 45.9 | element 2 |
| 4 | 73.333 | 24.444 | air |  |
| 5 | 107.778 | 23.611 | 1.80411 / 46.4 | element 3 |
| 6 | -116.667 | 44.444 | 1.50137 / 56.5 | element 4 |
| 7 | 432.031 | 22.222 | air |  |
| 8 | -74.194 | 12.222 | 1.80411 / 46.4 | element 5 |
| 9 | -52.778 | 2.778 | 1.7847 / 26.1 | element 6 |
| 10 | 515.056 | 4.722 | air |  |
| 11 | -314.667 | 11.111 | 1.7725 / 49.5 | element 7 |
| 12 | -87.5 | 0.139 | air |  |
| 13 | -2777.778 | 10.556 | 1.7725 / 49.5 | element 8 |
| 14 | -151.25 | 0.139 | air |  |
| 15 | 291.669 | 9.444 | 1.713 / 53.9 | element 9 |
| 16 | -304.097 | 106.44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 106.44 | mm | 0.426 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 6 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003576360_Example01_Tale27.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
