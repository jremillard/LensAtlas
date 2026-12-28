# Wide-angle lens, 11 elements, 100 mm, f/2

- lens: US4210388A/example-1
- source: US4210388A
- example: Example 1 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Large-aperture wide-angle lens
system for photographic cameras". It has 11 elements with spherical surfaces only. The focal length
is 100 mm at f/2, with a half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 13. The lens table prints only the whole space. The Zemax file has the
  stop 2.21 behind surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.67 | 18.6 | 1.639 / 44.9 | element 1 |
| 2 | 529.3 | 0.6 | air |  |
| 3 | 101.53 | 6.28 | 1.734 / 51.5 | element 2 |
| 4 | 52.977 | 23.26 | air |  |
| 5 | 227.95 | 5.63 | 1.7725 / 49.6 | element 3 |
| 6 | 62.233 | 10.7 | air |  |
| 7 | 640.47 | 15.86 | 1.61659 / 36.6 | element 4 |
| 8 | infinity | 3.26 | air |  |
| 9 | infinity | 23.26 | 1.61659 / 36.6 | element 5 |
| 10 | -2015.3 | 0.47 | air |  |
| 11 | 110.65 | 6.98 | 1.6968 / 55.5 | element 6 |
| 12 | 68.419 | 36.28 | 1.5934 / 34.8 | element 7 |
| 13 | -170.19 | 17.67 | air |  |
| 14 | -1046.5 | 17.58 | 1.72 / 43.7 | element 8 |
| 15 | -88.372 | 6.98 | 1.84666 / 23.9 | element 9 |
| 16 | 212.47 | 10 | air |  |
| 17 | -232.47 | 13.95 | 1.713 / 53.9 | element 10 |
| 18 | -88.093 | 0.47 | air |  |
| 19 | 459.95 | 13.95 | 1.72 / 50.2 | element 11 |
| 20 | -199.86 | 177.3445 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004210388_Example01P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The text prints the radius of surface 17, 20 with the other sign. With the sign used here, which
  is that of the Zemax file, the printed focal length follows.
- The Zemax file is 0.21 times as large as the lens in the patent.
