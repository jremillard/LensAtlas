# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US3552833A/example-1
- source: US3552833A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 18
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens from the patent "PHOTOGRAPHIC GAUSS TYPE OBJECTIVE". It has 6 elements with spherical
surfaces only. The focal length is 1 mm at f/2.8, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.09108 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6373 | 0.06 | 1.74795 / 44.5 | element 1 |
| 2 | 1.2995 | 0.039 | air |  |
| 3 | 0.2895 | 0.1029 | 1.69282 / 49.5 | element 2 |
| 4 | 1.1521 | 0.0331 | 1.67764 / 32 | element 3 |
| 5 | 0.1928 | 0.2234 | air |  |
| 6 | -0.202 | 0.0359 | 1.7407 / 26.2 | element 4 |
| 7 | -0.2853 | 0.0028 | air |  |
| 8 | -1.1428 | 0.0432 | 1.62287 / 60.1 | element 5 |
| 9 | -0.4434 | 0.0028 | air |  |
| 10 | -0.5971 | 0.044 | 1.61521 / 58.4 | element 6 |
| 11 | -0.3237 | 0.6838 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.6838 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003552833_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
