# Camera lens, 8 elements, 100 mm, f/4.1

- lens: US4660940A/example-3
- source: US4660940A
- example: Example 3 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.1
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha-Nai from the patent "Small-sized wide-angle
lens". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4.1, with a
half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2661.09 | 8.142 | 1.51633 / 64.1 | element 1 |
| 2 | -581.075 | 0.354 | air |  |
| 3 | 138.923 | 4.425 | 1.67003 / 47.3 | element 2 |
| 4 | 44.532 | 22.213 | air |  |
| 5 | -132.516 | 3.54 | 1.62004 / 36.3 | element 3 |
| 6 | 74.338 | 12.761 | air |  |
| 7 | 983.662 | 9.452 | 1.71736 / 29.5 | element 4 |
| 8 | -143.762 | 0.531 | air |  |
| 9 | 71.417 | 21.062 | 1.65844 / 50.9 | element 5 |
| 10 | -181.489 | 37.54 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 143.829 | 9.982 | 1.6968 / 55.5 | element 6 |
| 13 | -34.956 | 5.381 | 1.834 / 37.2 | element 7 |
| 14 | 89.384 | 4.425 | air |  |
| 15 | infinity | 5.823 | 1.6968 / 55.5 | element 8 |
| 16 | -65.134 | 136.3738 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004660940_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 6: 12.761 here, 12.7618 there;
  thickness of surface 7: 9.452 here, 9.45272 there; thickness of surface 13: 5.381 here, 5.38182
  there; thickness of surface 15: 5.823 here, 5.82363 there.
- The Zemax file is 0.55 times as large as the lens in the patent.
