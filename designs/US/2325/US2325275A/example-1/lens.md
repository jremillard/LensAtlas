# Wide-angle lens, 5 elements, 100 mm, f/6.3

- lens: US2325275A/example-1
- source: US2325275A
- example: Example 1 (the only one), page 3 of the PDF
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens from the patent "Photographic objective". It has 5 elements with spherical
surfaces only. The focal length is 100 mm at f/6.3, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.4 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.44 | 4.4 | 1.6109 / 57.2 | element 1 |
| 2 | 19.72 | 0.8 | air |  |
| 3 | 21.1 | 1.97 | 1.6109 / 57.2 | element 2 |
| 4 | 25.1 | 0.95 | air |  |
| 5 | 13.08 | 0.69 | 1.72 / 29.3 | element 3 |
| 6 | 10.87 | 16.14 | air |  |
| 7 | -10.87 | 0.65 | 1.72 / 29.3 | element 4 |
| 8 | -13.14 | 1.51 | air |  |
| 9 | -26.34 | 7.87 | 1.6109 / 57.2 | element 5 |
| 10 | -18.04 | 79.8477 | air | to the image |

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
  `US02325275-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent prints the radii without signs. The signs are those of the Zemax file; the printed
  focal length follows with them.
- The Zemax file differs from the patent: index of surface 1: 1.6109 here, 1.62278 there; index of
  surface 3: 1.6109 here, 1.62278 there; index of surface 9: 1.6109 here, 1.62278 there.
