# Camera lens, 8 elements, 1 mm, f/2

- lens: US3844640A/example-1
- source: US3844640A
- example: Example 1 (the only one), page 4 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "LARGE-APERTURE WIDE-ANGLE PHOTOGRAPHIC
LENS SYSTEM". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2, with
a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 0.04784 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7781 | 0.1941 | 1.7234 / 37.9 | element 1 |
| 2 | 1.9389 | 0.004 | air |  |
| 3 | 1.0004 | 0.0639 | 1.5163 / 64 | element 2 |
| 4 | 0.3198 | 0.3317 | air |  |
| 5 | 81.3104 | 0.0833 | 1.8052 / 25.4 | element 3 |
| 6 | 0.7185 | 0.0157 | air |  |
| 7 | 0.7053 | 0.1441 | 1.8061 / 40.8 | element 4 |
| 8 | -1.3701 | 0.0285 | 1.699 / 30.1 | element 5 |
| 9 | -1.9958 | 0.1347 | air |  |
| 10 | -0.8004 | 0.1247 | 1.7174 / 29.5 | element 6 |
| 11 | 4.5543 | 0.04 | air |  |
| 12 | -1.74 | 0.111 | 1.7292 / 54.6 | element 7 |
| 13 | -0.5547 | 0.0029 | air |  |
| 14 | 2.6372 | 0.0833 | 1.6968 / 55.6 | element 8 |
| 15 | -1.601 | 1.1338 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.1338 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003844640_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
