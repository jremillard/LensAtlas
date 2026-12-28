# Telephoto lens, 6 elements, 100 mm, f/2

- lens: US4062630A/example-5
- source: US4062630A
- example: Example 5 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Telephoto lens system". It has 6 elements
with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 8.73 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.015 | 8.22 | 1.717 / 48.1 | element 1 |
| 2 | 311.111 | 0.37 | air |  |
| 3 | 38.148 | 2.74 | 1.62606 / 39.1 | element 2 |
| 4 | 22.593 | 13.26 | 1.58913 / 61.2 | element 3 |
| 5 | 200 | 2.59 | air |  |
| 6 | infinity | 8.89 | 1.74 / 28.2 | element 4 |
| 7 | -34.815 | 1.19 | 1.71736 / 29.5 | element 5 |
| 8 | 22.797 | 25.11 | air |  |
| 9 | 63.661 | 8.89 | 1.71736 / 29.5 | element 6 |
| 10 | 624.694 | 29.22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 5 |
| bf | paraxial focus from the last surface of the table |  | 29.22 | mm | 0.117 | printed | the lens table of Example 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004062630_Example05_Tale30.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 1.35 times as large as the lens in the patent.
