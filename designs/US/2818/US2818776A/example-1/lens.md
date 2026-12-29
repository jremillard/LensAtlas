# Camera lens, 5 elements, 100 mm, f/2.3

- lens: US2818776A/example-1
- source: US2818776A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.3
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Objective lens". It has 5 elements with spherical surfaces only. The
focal length is 100 mm at f/2.3, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 9.3 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.8 | 6.33 | 1.67 / 47.2 | element 1 |
| 2 | 136.38 | 1 | air |  |
| 3 | 41.76 | 11.14 | 1.657 / 50.9 | element 2 |
| 4 | -226 | 3.16 | 1.668 / 32.3 | element 3 |
| 5 | 24.95 | 16.82 | air |  |
| 6 | -25.27 | 9.26 | 1.649 / 33.8 | element 4 |
| 7 | -35.89 | 0.08 | air |  |
| 8 | 985.84 | 8.11 | 1.62 / 60.3 | element 5 |
| 9 | -52.05 | 70.0098 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02818776-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.668 here, 1.6727 there.
