# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US2622479A/example-1
- source: US2622479A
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

A camera lens from the patent "Three-component objective". It has 5 elements with spherical surfaces
only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 12.18 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.84 | 5 | 1.6427 / 58 | element 1 |
| 2 | 215 | 0.35 | air |  |
| 3 | 30.23 | 6.6 | 1.6427 / 58 | element 2 |
| 4 | 60.96 | 6.4 | 1.5016 / 56.5 | element 3 |
| 5 | infinity | 4.6 | 1.6726 / 32.3 | element 4 |
| 6 | 20.38 | 29.6 | air |  |
| 7 | 71.63 | 3.3 | 1.6979 / 31.1 | element 5 |
| 8 | 221.8 | 40.7102 | air | to the image |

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
  `US02622479-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 7: 1.6979 here, 1.68893 there.
