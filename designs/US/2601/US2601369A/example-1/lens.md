# Camera lens, 4 elements, 1 mm, f/2.67

- lens: US2601369A/example-1
- source: US2601369A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.67
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three-component optical objectives". It has 4 elements with spherical
surfaces only. The focal length is 1 mm at f/2.67, with a half field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.01988 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3509 | 0.13 | 1.657 / 50.8 | element 1 |
| 2 | infinity | 0.04 | air |  |
| 3 | -0.7752 | 0.02 | 1.6535 / 33.5 | element 2 |
| 4 | 0.3012 | 0.05 | air |  |
| 5 | 2.8571 | 0.02 | 1.7 / 41.2 | element 3 |
| 6 | 0.207 | 0.143 | 1.744 / 44.7 | element 4 |
| 7 | -0.5474 | 0.7947 | air | to the image |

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
  `US02601369-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 5: 1.7 here, 1.7 there.
