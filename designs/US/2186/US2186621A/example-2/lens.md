# Camera lens, 8 elements, 100 mm, f/1.5

- lens: US2186621A/example-2
- source: US2186621A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens system". It has 8 elements with spherical surfaces only. The
focal length is 100 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.16 | 9.3 | 1.6689 / 48.8 | element 1 |
| 2 | 322.58 | 0.23 | air |  |
| 3 | 35.86 | 11.1 | 1.6689 / 48.8 | element 2 |
| 4 | 77.31 | 7.4 | 1.4645 / 65.7 | element 3 |
| 5 | infinity | 1.9 | 1.7219 / 28.7 | element 4 |
| 6 | 23.38 | 15.56 | air |  |
| 7 | 914 | 3.04 | 1.5325 / 46.2 | element 5, stop |
| 8 | 53.13 | 19.92 | 1.6689 / 48.8 | element 6 |
| 9 | -22.09 | 2.37 | 1.6043 / 56.3 | element 7 |
| 10 | -227.7 | 0.1 | air |  |
| 11 | 272.8 | 4.5 | 1.6689 / 48.8 | element 8 |
| 12 | infinity | 42.5861 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02186621-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.6689 here, 1.66672 there; index of
  surface 3: 1.6689 here, 1.66672 there; index of surface 8: 1.6689 here, 1.66672 there; index of
  surface 9: 1.6043 here, 1.60738 there; index of surface 11: 1.6689 here, 1.66672 there.
