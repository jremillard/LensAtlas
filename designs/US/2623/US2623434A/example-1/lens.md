# Camera lens, 5 elements, 17.5 mm, f/2.7

- lens: US2623434A/example-1
- source: US2623434A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.5
- f_number: 2.7
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three-component wide-angle camera objective". It has 5 elements with
spherical surfaces only. The focal length is 17.5 mm at f/2.7, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.43 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.1 | 1.46 | 1.6716 / 47.5 | element 1 |
| 2 | 11.66 | 0.1 | air |  |
| 3 | 5.41 | 1.62 | 1.617 / 55 | element 2 |
| 4 | 6.51 | 0.5 | 1.649 / 33.8 | element 3 |
| 5 | 3.29 | 5.49 | air |  |
| 6 | -25.76 | 0.73 | 1.689 / 30.9 | element 4 |
| 7 | 15.78 | 2.41 | 1.6716 / 47.5 | element 5 |
| 8 | -6.51 | 14.9107 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5 | mm | 0.07 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02623434-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.6716 here, 1.67003 or 1.67003 there;
  thickness of surface 5: 5.49 here, 3.73976 there; index of surface 6: 1.689 here, 1.69892 there;
  index of surface 7: 1.6716 here, 1.67003 or 1.67003 there.
