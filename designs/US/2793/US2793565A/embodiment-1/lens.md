# Camera lens, 6 elements, 100 mm

- lens: US2793565A/embodiment-1
- source: US2793565A
- example: Embodiment 1, page 2 of the PDF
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

A camera lens from the patent "Photographic objective comprising a rear collective part and a front
dispersive meniscus part". It has 6 elements with spherical surfaces only. The focal length is 100
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.55 behind surface 7, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.42 | 6.74 | 1.6224 / 60.3 | element 1 |
| 2 | 64.09 | 72.83 | air |  |
| 3 | 75.83 | 8.09 | 1.6051 / 42.2 | element 2 |
| 4 | infinity | 5.39 | air |  |
| 5 | 30.48 | 9.71 | 1.6583 / 51 | element 3 |
| 6 | 167.09 | 3.24 | 1.6645 / 35.9 | element 4 |
| 7 | 21.91 | 15.64 | air |  |
| 8 | -25.4 | 3.24 | 1.7588 / 26.7 | element 5 |
| 9 | -37.41 | 0.27 | air |  |
| 10 | -237.54 | 9.31 | 1.6224 / 60.3 | element 6 |
| 11 | -36.14 | 98.7402 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02793565-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.6224 here, 1.62041 there; index of
  surface 3: 1.6051 here, 1.60323 there; thickness of surface 7: 15.64 here, 15.4599 there; index of
  surface 8: 1.7588 here, 1.76182 there; index of surface 10: 1.6224 here, 1.62041 there.
