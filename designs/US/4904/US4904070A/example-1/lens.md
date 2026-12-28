# Telephoto lens, 8 elements, 100 mm, f/4

- lens: US4904070A/example-1
- source: US4904070A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of
2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 12. The lens table prints only the whole space. The Zemax file has the
  stop 9.34 behind surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.513 | 4.12 | 1.497 / 81.6 | element 1 |
| 2 | -61.263 | 5.68 | air |  |
| 3 | -38.8 | 1.02 | 1.7432 / 49.3 | element 2 |
| 4 | 74.986 | 0.17 | air |  |
| 5 | 33.257 | 3.38 | 1.497 / 81.6 | element 3 |
| 6 | -74.428 | 21.09 | air |  |
| 7 | 14.955 | 0.76 | 1.6935 / 53.2 | element 4 |
| 8 | 8.818 | 2.46 | 1.48749 / 70.2 | element 5 |
| 9 | 37.668 | 7.03 | air |  |
| 10 | -51501.726 | 0.67 | 1.78472 / 25.7 | element 6 |
| 11 | -50.118 | 0.51 | 1.58913 / 61.2 | element 7 |
| 12 | 13.345 | 11.34 | air |  |
| 13 | -27.743 | 0.85 | 1.5927 / 35.3 | element 8 |
| 14 | -19.183 | 22.2737 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004904070_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 6 times as large as the lens in the patent.
