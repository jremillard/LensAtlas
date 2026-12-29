# Telephoto lens, 9 elements, 194.99 mm, f/2.8

- lens: US5325234A/example-3
- source: US5325234A
- example: Example 3 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 194.99
- f_number: 2.8
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 194.99 mm at f/2.8, with a half
field of 6.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.68 behind surface 10, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.908 | 7.95 | 1.48749 / 70.2 | element 1 |
| 2 | -2636.865 | 0.2 | air |  |
| 3 | 51.123 | 11.52 | 1.497 / 81.6 | element 2 |
| 4 | 164.776 | 0.93 | air |  |
| 5 | 43.35 | 9.06 | 1.497 / 81.6 | element 3 |
| 6 | 91.353 | 1.32 | air |  |
| 7 | 136.23 | 2.5 | 1.60342 / 38 | element 4 |
| 8 | 30.814 | 22.85 | air |  |
| 9 | 85.131 | 3.82 | 1.48749 / 70.2 | element 5 |
| 10 | 221.111 | 4.68 | air |  |
| 11 | 1222.499 | 5.08 | 1.7495 / 35.3 | element 6 |
| 12 | -41.415 | 2 | 1.7 / 48.1 | element 7 |
| 13 | 41.415 | 25 | air |  |
| 14 | -45.697 | 2 | 1.80518 / 25.4 | element 8 |
| 15 | -60.076 | 5.67 | air |  |
| 16 | 92.618 | 4.43 | 1.54072 / 47.2 | element 9 |
| 17 | -92.618 | 67.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 194.99 | mm | 0.78 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 67.5 | mm | 0.27 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005325234_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d10 = 4.68, 17.6; d13 = 25, 12.08.
- The Zemax file has the stop at this distance for an object at infinity. It lies elsewhere in the
  close-focus position.
