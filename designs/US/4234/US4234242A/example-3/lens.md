# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4234242A/example-3
- source: US4234242A
- example: Example 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Gauss type photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 11.58 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.968 | 6.79 | 1.76682 / 46.81 | element 1 |
| 2 | 3352.693 | 0.19 | air |  |
| 3 | 38.776 | 8.05 | 1.79713 / 45.62 | element 2 |
| 4 | 66.579 | 2.52 | air |  |
| 5 | 134.941 | 1.94 | 1.71714 / 29.49 | element 3 |
| 6 | 31.254 | 22.199 | air |  |
| 7 | -32.533 | 1.94 | 1.64841 | element 4 |
| 8 | -423.785 | 9.6 | 1.76682 / 46.81 | element 5 |
| 9 | -40.463 | 0.19 | air |  |
| 10 | 760.402 | 5.53 | 1.71313 / 53.94 | element 6 |
| 11 | -104.405 | 74.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 74.2 | mm | 0.297 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004234242_Example03_Tale60.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 0.5 times as large as the lens in the patent.
