# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US2622480A/example-1
- source: US2622480A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 6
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

A camera lens from the patent "Four-component objective composed of six lenses". It has 6 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.88 | 5.99 | 1.691 / 54.8 | element 1 |
| 2 | 103.46 | 0.57 | air |  |
| 3 | 30.46 | 11.12 | 1.6645 / 35.8 | element 2 |
| 4 | -94.08 | 1.71 | 1.7387 / 28.3 | element 3 |
| 5 | 25.18 | 6.13 | air |  |
| 6 | infinity | 4.28 | 1.5014 / 56.5 | element 4, stop |
| 7 | 33.5 | 34.93 | 1.691 / 54.8 | element 5 |
| 8 | -57.2 | 3.14 | air |  |
| 9 | -36.07 | 6.42 | 1.5163 / 60.6 | element 6 |
| 10 | -114.25 | 44.9724 | air | to the image |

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
  `US02622480-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 9: 1.5163 here, 1.51112 there.
