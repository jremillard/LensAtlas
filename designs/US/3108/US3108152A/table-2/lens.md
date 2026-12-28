# Telephoto lens, 5 elements, 1 mm, f/2.8

- lens: US3108152A/table-2
- source: US3108152A
- example: Table 2, page 2 of the PDF
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 9
- wavelength_um: 0.5461
- reading: AI

## Description

A telephoto lens from the patent "Four member objectve lens". It has 5 elements with spherical
surfaces only. The focal length is 1 mm at f/2.8, with a half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.04248 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.62637 | 0.05 | 1.62303 / 60.1 | element 1 |
| 2 | 1.0841 | 0.0006 | air |  |
| 3 | 0.45154 | 0.042 | 1.62303 / 60.1 | element 2 |
| 4 | 0.67283 | 0.0006 | air |  |
| 5 | 0.30417 | 0.07378 | 1.55897 / 58.3 | element 3 |
| 6 | infinity | 0.1312 | 1.67764 / 32 | element 4 |
| 7 | 0.19572 | 0.167 | air |  |
| 8 | 0.51413 | 0.028 | 1.69416 / 30.9 | element 5 |
| 9 | 1.41901 | 0.4812 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table 2 |
| bf | paraxial focus from the last surface of the table |  | 0.4812 | mm | 0.006 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003108152_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
