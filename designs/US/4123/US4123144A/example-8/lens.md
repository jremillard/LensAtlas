# Camera lens, 6 elements, 100 mm, f/2

- lens: US4123144A/example-8
- source: US4123144A
- example: Example 8 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 22.5
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Ernst Leitz Wetzlar GmbH from the patent "Four-member gauss objective". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 22.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.13 | 7.67 | 1.7343 / 28.19 | element 1 |
| 2 | 375.73 | 0.38 | air |  |
| 3 | 39.43 | 13.8 | 1.67133 / 41.64 | element 2 |
| 4 | infinity | 2.49 | 1.7919 / 25.55 | element 3 |
| 5 | 28.74 | 12.08 | air |  |
| 6 | infinity | 12.84 | air | stop |
| 7 | -28.74 | 1.92 | 1.65222 / 33.6 | element 4 |
| 8 | infinity | 10.03 | 1.79227 / 47.15 | element 5 |
| 9 | -39.43 | 0.38 | air |  |
| 10 | infinity | 7.09 | 1.79227 / 47.15 | element 6 |
| 11 | -82.13 | 71.77 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 8 |
| bf | paraxial focus from the last surface of the table |  | 71.77 | mm | 0.287 | printed | the lens table of Example 8 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US004123144_Example08P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
