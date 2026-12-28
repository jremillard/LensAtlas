# Camera lens, 6 elements, 100 mm, f/2

- lens: US2687064A/example-1
- source: US2687064A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three-component photographic objective formed of six-lens elements".
It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field
of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 5.73 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.57 | 8.58 | 1.6911 / 54.8 | element 1 |
| 2 | 240.32 | 0.38 | air |  |
| 3 | 36.81 | 10.11 | 1.6911 / 54.8 | element 2 |
| 4 | 74.38 | 7.44 | 1.48 / 70 | element 3 |
| 5 | -348.9 | 2.29 | 1.681 / 32 | element 4 |
| 6 | 25.22 | 9.73 | air |  |
| 7 | -144.95 | 7.63 | 1.5 / 56.5 | element 5 |
| 8 | 45.78 | 17.17 | 1.717 / 47.9 | element 6 |
| 9 | -82.12 | 54.6976 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02687064-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 7: 1.5 here, 1.5 there.
