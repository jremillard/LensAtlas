# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US2562012A/example-1
- source: US2562012A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three-component objective lens system". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.348 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46 | 4.3 | 1.6127 / 54.9 | element 1 |
| 2 | 110 | 0.21 | air |  |
| 3 | 29.3 | 11 | 1.653 / 46.2 | element 2 |
| 4 | -92.17 | 2.36 | 1.741 / 34.5 | element 3 |
| 5 | 21.675 | 6.95 | air |  |
| 6 | -90 | 7 | 1.5012 / 56.6 | element 4 |
| 7 | 39.5 | 10 | 1.6913 / 54.9 | element 5 |
| 8 | -69.98 | 68.3497 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02562012-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.741 here, 1.7495 there.
- Field: the text only says that the full angle is 45 to 50 degrees.
