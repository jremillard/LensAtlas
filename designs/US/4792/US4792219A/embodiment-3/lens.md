# Camera lens, 9 elements, 100 mm, f/2.06

- lens: US4792219A/embodiment-3
- source: US4792219A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.06
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture long focus macro lens
system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/2.06, with
a half field of 13.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.7838 | 7.7996 | 1.6968 / 55.52 | element 1 |
| 2 | 1041.9554 | 0.1167 | air |  |
| 3 | 42.7287 | 14.0103 | 1.713 / 53.84 | element 2 |
| 4 | 76.1347 | 1.211 | air |  |
| 5 | 156.5924 | 3.822 | 1.74 / 28.29 | element 3 |
| 6 | 27.1363 | 11.8882 | air |  |
| 7 | infinity | 4.7775 | air | stop |
| 8 | -42.441 | 2.1221 | 1.56732 / 42.83 | element 4 |
| 9 | -532.6149 | 2.0221 | air |  |
| 10 | -112.3871 | 4.9997 | 1.744 / 44.73 | element 5 |
| 11 | -63.3587 | 0.1667 | air |  |
| 12 | 85.563 | 4.8331 | 1.7725 / 49.66 | element 6 |
| 13 | -153.0026 | 0.8888 | air |  |
| 14 | -1087.1052 | 2.111 | 1.51742 / 52.41 | element 7 |
| 15 | 53.3337 | 3.6554 | air |  |
| 16 | 105.3986 | 3.3331 | 1.69895 / 30.12 | element 8 |
| 17 | 70.6361 | 3.3554 | air |  |
| 18 | 70.5272 | 8.4995 | 1.6516 / 58.52 | element 9 |
| 19 | -118.0057 | 44.2864 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004792219_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.9 times as large as the lens in the patent.
