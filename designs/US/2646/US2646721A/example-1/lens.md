# Camera lens, 7 elements, 1 mm, f/1.5

- lens: US2646721A/example-1
- source: US2646721A
- example: Example 1 (the only one), page 4 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Gauss type photographic objective having two lens systems on opposite
sides of a diapragm". It has 7 elements with spherical surfaces only. The focal length is 1 mm at
f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1293 behind surface 7, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.66609 | 0.03364 | 1.70315 / 41.1 | element 1 |
| 2 | 0.41154 | 0.1327 | 1.62095 / 60.3 | element 2 |
| 3 | 1.96575 | 0.01028 | air |  |
| 4 | 0.41154 | 0.1327 | 1.62095 / 60.3 | element 3 |
| 5 | 1.96575 | 0.01495 | air |  |
| 6 | 2.45896 | 0.04859 | 1.5325 / 46.2 | element 4 |
| 7 | 0.24988 | 0.23362 | air |  |
| 8 | -0.29417 | 0.01962 | 1.64783 / 33.8 | element 5 |
| 9 | 0.98213 | 0.09812 | 1.61948 / 60.4 | element 6 |
| 10 | -0.41154 | 0.00374 | air |  |
| 11 | 2.45896 | 0.06448 | 1.70315 / 41.1 | element 7 |
| 12 | -0.60869 | 0.6002 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02646721-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.70315 here, 1.70154 there; thickness
  of surface 5: 0.01495 here, 0.0146 there; thickness of surface 6: 0.04859 here, 0.0186 there;
  thickness of surface 7: 0.23362 here, 0.224 there; index of surface 11: 1.70315 here, 1.70154
  there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
