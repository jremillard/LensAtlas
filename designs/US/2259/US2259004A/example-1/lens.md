# Camera lens, 7 elements, 100 mm, f/1.5

- lens: US2259004A/example-1
- source: US2259004A
- example: Example 1, page 4 of the PDF
- type: camera lens
- elements: 7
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

A camera lens from the patent "Photographic objective". It has 7 elements with spherical surfaces
only. The focal length is 100 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.61 behind surface 7, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.3 | 12.77 | 1.618 / 53.8 | element 1 |
| 2 | 425.8 | 0.56 | air |  |
| 3 | 58.8 | 5.62 | 1.568 / 42.7 | element 2 |
| 4 | 33.7 | 15.38 | 1.637 / 55.7 | element 3 |
| 5 | 151.3 | 5.17 | air |  |
| 6 | -303.7 | 3.37 | 1.672 / 32.2 | element 4 |
| 7 | 32.8 | 14.61 | air |  |
| 8 | 118 | 18.36 | 1.637 / 55.7 | element 5 |
| 9 | -30.6 | 3.37 | 1.522 / 50.7 | element 6 |
| 10 | 67.4 | 11.23 | 1.671 / 47 | element 7 |
| 11 | -125.9 | 46.9971 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02259004-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.637 here, 1.63854 there; index of
  surface 8: 1.637 here, 1.63854 there.
- Field: the text only says that lenses of this kind cover more than 20 degrees from the axis.
