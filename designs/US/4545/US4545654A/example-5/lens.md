# Telephoto lens, 8 elements, 100 mm, f/2.9

- lens: US4545654A/example-5
- source: US4545654A
- example: Example 5 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Bright telephoto lens". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half field
of 3.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.105 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.602 | 4.952 | 1.48749 / 70.1 | element 1 |
| 2 | -140.306 | 0.383 | air |  |
| 3 | 40.431 | 6.138 | 1.497 / 81.6 | element 2 |
| 4 | -103.959 | 0.554 | air |  |
| 5 | -96.691 | 2.423 | 1.7432 / 49.3 | element 3 |
| 6 | 31.576 | 0.51 | air |  |
| 7 | 29.917 | 5.462 | 1.497 / 81.6 | element 4 |
| 8 | -1171.904 | 12.459 | air |  |
| 9 | -60.204 | 1.469 | 1.8061 / 40.9 | element 5 |
| 10 | 136.017 | 5.446 | air |  |
| 11 | -120.408 | 1.76 | 1.72151 / 29.2 | element 6 |
| 12 | -39.924 | 11.883 | air |  |
| 13 | 25.068 | 1.656 | 1.6935 / 53.2 | element 7 |
| 14 | 75.232 | 6.319 | air |  |
| 15 | 29.476 | 1.148 | 1.65844 / 50.9 | element 8 |
| 16 | 12.495 | 30.1772 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004545654_Example05P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 3.89 times as large as the lens in the patent.
