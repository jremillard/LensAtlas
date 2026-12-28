# Camera lens, 6 elements, 10 mm

- lens: US7054076B2/table-3
- source: US7054076B2
- example: Table 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pinotage, L.L.C. from the patent "Lens assembly and optical imaging system using
same". It has 6 elements with spherical surfaces only. The focal length is 10 mm, with a half field
of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.172 | 1.07 | 1.788 / 47.47 | element 1 |
| 2 | 48.384 | 0.161 | air |  |
| 3 | 4.449 | 1.423 | 1.744 / 44.72 | element 2 |
| 4 | infinity | 0.718 | 1.717 / 29.51 | element 3 |
| 5 | 2.87 | 0.369 | air |  |
| 6 | infinity | 0.435 | air | stop |
| 7 | -5.214 | 0.694 | 1.673 / 32.21 | element 4 |
| 8 | 7.935 | 1.196 | 1.744 / 44.72 | element 5 |
| 9 | -7.935 | 0.126 | air |  |
| 10 | 15.546 | 2.26 | 1.713 / 53.83 | element 6 |
| 11 | -15.546 | 5.1212 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Table 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07054076-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
