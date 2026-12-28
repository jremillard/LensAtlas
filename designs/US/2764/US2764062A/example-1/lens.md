# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US2764062A/example-1
- source: US2764062A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three component photographic objective". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 5.77 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.267 | 1.895 | 1.72342 / 38 | element 1 |
| 2 | 25.576 | 8.971 | 1.717 / 47.9 | element 2 |
| 3 | 448.298 | 5.812 | air |  |
| 4 | -82.048 | 1.706 | 1.62536 / 35.6 | element 3 |
| 5 | 33.138 | 7.77 | air |  |
| 6 | 4482.98 | 1.769 | 1.58144 / 40.8 | element 4 |
| 7 | 38.822 | 9.729 | 1.717 / 47.9 | element 5 |
| 8 | -55.631 | 80.2441 | air | to the image |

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
  `US02764062-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
