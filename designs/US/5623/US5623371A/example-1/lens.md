# Camera lens, 9 elements, 51.25 mm, f/2.85

- lens: US5623371A/example-1
- source: US5623371A
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.25
- f_number: 2.85
- half_field_deg: 23.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Macro lens system". It has 9 elements
with spherical surfaces only. The focal length is 51.25 mm at f/2.85, with a half field of 23.06
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.06 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.2667 | 1.7 | 1.74077 / 27.79 | element 1 |
| 2 | -78.065 | 0.14 | air |  |
| 3 | 52.2906 | 3.399 | 1.83481 / 42.72 | element 2 |
| 4 | -71.9177 | 2.0797 | air |  |
| 5 | 24.7464 | 2.694 | 1.83481 / 42.72 | element 3 |
| 6 | 49.8603 | 0.84 | air |  |
| 7 | 451.2577 | 1.15 | 1.57501 / 41.49 | element 4 |
| 8 | 17.4021 | 3.8711 | air |  |
| 9 | infinity | 5.14 | air | stop |
| 10 | -14.452 | 1.45 | 1.69895 / 30.12 | element 5 |
| 11 | -653.482 | 4.094 | 1.7725 / 49.6 | element 6 |
| 12 | -20.0807 | 0.298 | air |  |
| 13 | -108.7353 | 2.382 | 1.83481 / 42.72 | element 7 |
| 14 | -34.3854 | 0.83 | air |  |
| 15 | -60.7588 | 4.977 | 1.58144 / 40.77 | element 8 |
| 16 | -21.6357 | 0.554 | air |  |
| 17 | -21.4059 | 1.9 | 1.834 / 37.17 | element 9 |
| 18 | -38.0724 | 38.5015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.25 | mm | 0.205 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05623371-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d4 = 2.0797, 1.815, 0.4; d8 = 3.8711, 4.7744, 3.5918; d14 = 0.83, 6.0191, 52.2127.
