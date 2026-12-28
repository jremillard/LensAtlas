# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US3731989A/example-1
- source: US3731989A
- example: Example 1, page 6 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "WIDE ANGLE PHOTOGRAPHIC LENS SYSTEM". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 8 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.1 | 4.2 | 1.5168 / 64.2 | element 1 |
| 2 | 41.9 | 27.8 | air |  |
| 3 | 68.1 | 36.1 | 1.713 / 53.9 | element 2 |
| 4 | -133.3 | 17.5 | air |  |
| 5 | -58.3 | 4.4 | 1.74077 / 27.5 | element 3 |
| 6 | 143.6 | 3.9 | air |  |
| 7 | -76.7 | 7.2 | 1.77279 / 49.5 | element 4 |
| 8 | -46.4 | 0.3 | air |  |
| 9 | 305.6 | 6.7 | 1.713 / 53.9 | element 5 |
| 10 | -109.95 | 107.345 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 107.345 | mm | 0.429 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 6 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003731989_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
