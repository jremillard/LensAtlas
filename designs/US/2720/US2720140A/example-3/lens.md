# Camera lens, 5 elements, 1 mm, f/4

- lens: US2720140A/example-3
- source: US2720140A
- example: Example 3, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three component photographic objective of five lens elements". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.111 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.494833 | 0.07259 | 1.66672 / 48.4 | element 1 |
| 2 | 1.54246 | 0.00165 | air |  |
| 3 | 0.227492 | 0.10558 | 1.62041 / 60.3 | element 2 |
| 4 | -2.86392 | 0.01485 | 1.72342 / 38 | element 3 |
| 5 | 0.161049 | 0.20456 | air |  |
| 6 | 3.50314 | 0.07259 | 1.70154 / 41.1 | element 4 |
| 7 | -0.171825 | 0.06929 | 1.6014 / 38.3 | element 5 |
| 8 | -2.48007 | 0.5358 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US002720140_Example03P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 6: 3.50314 here, 3.60314 there.
