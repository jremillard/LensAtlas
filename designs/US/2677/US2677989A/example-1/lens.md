# Camera lens, 6 elements, 100 mm, f/2.3

- lens: US2677989A/example-1
- source: US2677989A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four-component objective of the modified gauss-type". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 11.2 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.597 | 4.33 | 1.6676 / 41.9 | element 1 |
| 2 | 103.826 | 0.19 | air |  |
| 3 | 30.103 | 9.14 | 1.7015 / 41.1 | element 2 |
| 4 | 113.56 | 0.04 | air |  |
| 5 | 113.56 | 3.46 | 1.7552 / 27.5 | element 3 |
| 6 | 19.251 | 21.198 | air |  |
| 7 | -21.522 | 2.16 | 1.5625 / 42.8 | element 4 |
| 8 | -29.051 | 0.04 | air |  |
| 9 | -133.027 | 9.19 | 1.6785 / 55.5 | element 5 |
| 10 | -21.349 | 3.03 | 1.5695 / 49.2 | element 6 |
| 11 | -37.551 | 69.66 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 69.66 | mm | 0.279 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02677989-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 2: 103.826 here, 106.814 there; index of
  surface 7: 1.5625 here, 1.56732 there.
