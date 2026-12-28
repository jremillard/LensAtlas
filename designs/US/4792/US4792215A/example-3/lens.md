# Camera lens, 7 elements, 36 mm, f/4.1

- lens: US4792215A/example-3
- source: US4792215A
- example: Example 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 4.1
- half_field_deg: 32.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements
with spherical surfaces only. The focal length is 36 mm at f/4.1, with a half field of 32.25
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 40.34 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.72 | 1.98 | 1.834 / 37.2 | element 1 |
| 2 | 28.7 | 4.24 | air |  |
| 3 | 69.12 | 1.88 | 1.8061 / 40.9 | element 2 |
| 4 | 33.15 | 2.95 | air |  |
| 5 | 31.885 | 5.37 | 1.80518 / 25.4 | element 3 |
| 6 | 89.072 | 41.111 | air |  |
| 7 | 39.6 | 3.5 | 1.744 / 44.7 | element 4 |
| 8 | -132.321 | 0.1 | air |  |
| 9 | 21.2 | 4.04 | 1.65844 / 50.9 | element 5 |
| 10 | 193.485 | 0.64 | air |  |
| 11 | -206.849 | 6.04 | 1.80518 / 25.4 | element 6 |
| 12 | 16.57 | 6.7 | air |  |
| 13 | -92.459 | 2.23 | 1.58144 / 40.8 | element 7 |
| 14 | -28.475 | 42.3869 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004792215_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
