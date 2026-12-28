# Camera lens, 3 elements, 100 mm, f/2.8

- lens: US2818777A/table-1
- source: US2818777A
- example: Table 1, page 2 of the PDF
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Triplet type objective lens". It has 3 elements with spherical
surfaces only. The focal length is 100 mm at f/2.8, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 6.08 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.09 | 6.06 | 1.7 / 48 | element 1 |
| 2 | 3441.3 | 11.42 | air |  |
| 3 | -53.4 | 1.61 | 1.72 / 29.3 | element 2 |
| 4 | 45.1 | 10.08 | air |  |
| 5 | 292.5 | 5.85 | 1.72 / 47.5 | element 3 |
| 6 | -42.1 | 82.9979 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02818777-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.7 here, 1.7 there.
