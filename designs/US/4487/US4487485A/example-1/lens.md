# Camera lens, 9 elements, 100 mm, f/2.8

- lens: US4487485A/example-1
- source: US4487485A
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus wide-angle
photographic lens system". It has 9 elements with spherical surfaces only. The focal length is 100
mm at f/2.8, with a half field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 3.889 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 391.289 | 7.04 | 1.58913 / 61 | element 1 |
| 2 | 5866.233 | 0.22 | air |  |
| 3 | 71.556 | 3.33 | 1.48749 / 70.1 | element 2 |
| 4 | 38.809 | 17.11 | air |  |
| 5 | 144.444 | 2.89 | 1.48749 / 70.1 | element 3 |
| 6 | 47.511 | 23.13 | air |  |
| 7 | 126.869 | 34.47 | 1.72 / 43.7 | element 4 |
| 8 | -30309.433 | 7.78 | air |  |
| 9 | 270 | 23.67 | 1.72 / 43.7 | element 5 |
| 10 | -91.867 | 4.33 | air |  |
| 11 | -174.198 | 11.89 | 1.80518 / 25.4 | element 6 |
| 12 | 118.222 | 6.18 | air |  |
| 13 | -169.133 | 5.56 | 1.83481 / 42.7 | element 7 |
| 14 | -82 | 0.22 | air |  |
| 15 | -2966.666 | 2.67 | 1.80518 / 25.4 | element 8 |
| 16 | 208 | 9.04 | 1.804 / 46.6 | element 9 |
| 17 | -152.087 | 137.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 137.8 | mm | 0.551 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004487485_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.45 times as large as the lens in the patent.
