# Camera lens, 6 elements, 100 mm

- lens: US2827835A/example-1
- source: US2827835A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Petzval type projection objective having a concavely curved image
surface". It has 6 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 3. The lens table prints only the whole space. The Zemax file has the
  stop 73.4 behind surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.2 | 15.6 | 1.5256 / 54.6 | element 1 |
| 2 | -66.71 | 3.9 | 1.72 / 29.3 | element 2 |
| 3 | -161.1 | 95.8 | air |  |
| 4 | 52.82 | 13.2 | 1.6968 / 56.2 | element 3 |
| 5 | -491.1 | 6.5 | air |  |
| 6 | 259.9 | 5.2 | 1.72 / 29.3 | element 4 |
| 7 | 23.35 | 13 | 1.5725 / 42.5 | element 5 |
| 8 | -158.7 | 5.5 | air |  |
| 9 | -53.33 | 1.3 | 1.8037 / 41.8 | element 6 |
| 10 | 440 | 8.6028 | air | to the image |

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
  `US02827835-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 9: 1.8037 here, 1.79952 there.
