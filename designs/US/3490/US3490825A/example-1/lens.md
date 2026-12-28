# Camera lens, 5 elements, 100 mm, f/4.5

- lens: US3490825A/example-1
- source: US3490825A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "HIGHLY CORRECTED WIDE BAND LENS SYSTEM". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of 16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 3.794 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.5 | 1.5 | 1.45854 / 69.6 | element 1 |
| 2 | 113.49 | 1 | air |  |
| 3 | 55.5 | 5 | 1.43387 / 94.9 | element 2 |
| 4 | -52.896 | 0.2 | air |  |
| 5 | 24.5 | 6 | 1.43387 / 94.9 | element 3 |
| 6 | -136.347 | 8.5 | air |  |
| 7 | -38 | 2 | 1.45854 / 69.6 | element 4 |
| 8 | 20.007 | 7 | air |  |
| 9 | 39 | 4 | 1.43387 / 94.9 | element 5 |
| 10 | -60.456 | 78.4842 | air | to the image |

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
  `US003490825_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
