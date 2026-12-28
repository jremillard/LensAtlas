# Camera lens, 6 elements, 1 mm, f/3.5

- lens: US2645974A/example-1
- source: US2645974A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High aperture wide angle six element gauss type objective lens
system". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with a
half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.05 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.603 | 0.068 | 1.5638 / 60.7 | element 1 |
| 2 | 2.595 | 0.005 | air |  |
| 3 | 0.472 | 0.098 | 1.6237 / 47 | element 2 |
| 4 | -3 | 0.024 | 1.5955 / 39.2 | element 3 |
| 5 | 0.323 | 0.1 | air |  |
| 6 | -0.331 | 0.017 | 1.5785 / 41.7 | element 4 |
| 7 | 0.798 | 0.124 | 1.6204 / 60.3 | element 5 |
| 8 | -0.428 | 0.004 | air |  |
| 9 | infinity | 0.09 | 1.6204 / 60.3 | element 6 |
| 10 | -0.866 | 0.8002 | air | to the image |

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
  `US002645974_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The site has the same lens a second time: `US02645974-1.zmx`.
