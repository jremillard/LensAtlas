# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US3560079A/example-1
- source: US3560079A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "PHOTOGRAPHIC LENS OF LARGE APERTURE RATIO HAVING LONG BACK FOCUS". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/1.4, with a half field of
23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1564 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7655 | 0.126 | 1.66446 / 35.9 | element 1 |
| 2 | 2.5053 | 0.0019 | air |  |
| 3 | 0.5736 | 0.1686 | 1.6935 / 53.4 | element 2 |
| 4 | 12.4041 | 0.0329 | 1.64831 / 33.8 | element 3 |
| 5 | 0.324 | 0.3256 | air |  |
| 6 | -0.2892 | 0.0407 | 1.69895 / 30.1 | element 4 |
| 7 | -3.876 | 0.1647 | 1.713 / 53.9 | element 5 |
| 8 | -0.4535 | 0.0039 | air |  |
| 9 | -2.3256 | 0.0833 | 1.6779 / 55.5 | element 6 |
| 10 | -0.6357 | 0.0019 | air |  |
| 11 | 1.5504 | 0.062 | 1.713 / 53.9 | element 7 |
| 12 | -16.8774 | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.75 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003560079_Example01_Tale44.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
