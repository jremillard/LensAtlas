# Camera lens, 6 elements, 1 mm, f/4.7

- lens: US2730015A/example-1
- source: US2730015A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.7
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four component wide angle photographic objective consisting of six
lens elements". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/4.7,
with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.06977 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.22544 | 0.0218 | 1.69842 / 30.1 | element 1 |
| 2 | 0.1923 | 0.01574 | air |  |
| 3 | 0.24219 | 0.04238 | 1.62094 / 60.2 | element 2 |
| 4 | -1.57425 | 0.01274 | 1.52584 / 51.3 | element 3 |
| 5 | 0.28821 | 0.12957 | air |  |
| 6 | -0.28821 | 0.01274 | 1.52584 / 51.3 | element 4 |
| 7 | 1.57425 | 0.04238 | 1.62094 / 60.2 | element 5 |
| 8 | -0.24219 | 0.02422 | air |  |
| 9 | -0.16106 | 0.0218 | 1.5325 / 46.2 | element 6 |
| 10 | -0.18237 | 0.8508 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02730015-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 8: -0.24219 here, -0.237024 there.
