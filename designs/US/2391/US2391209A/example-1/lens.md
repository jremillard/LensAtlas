# Camera lens, 6 elements, 1 mm, f/2

- lens: US2391209A/example-1
- source: US2391209A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective". It has 6 elements with spherical surfaces only.
The focal length is 1 mm at f/2, with a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.0785 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.581 | 0.0689 | 1.644 / 48.3 | element 1 |
| 2 | 1.841 | 0.003 | air |  |
| 3 | 0.3802 | 0.1023 | 1.644 / 48.3 | element 2 |
| 4 | -1.607 | 0.0304 | 1.621 / 36.1 | element 3 |
| 5 | 0.2597 | 0.157 | air |  |
| 6 | -0.2947 | 0.0304 | 1.651 / 33.5 | element 4 |
| 7 | 2.666 | 0.0901 | 1.644 / 48.3 | element 5 |
| 8 | -0.3684 | 0.003 | air |  |
| 9 | 6.33 | 0.0608 | 1.644 / 48.3 | element 6 |
| 10 | -0.8568 | 0.7124 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02391209-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.651 here, 1.64769 there.
