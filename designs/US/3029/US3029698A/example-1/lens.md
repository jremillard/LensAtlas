# Camera lens, 6 elements, 1 mm, f/1.9

- lens: US3029698A/example-1
- source: US3029698A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High-power photographic objective". It has 6 elements with spherical
surfaces only. The focal length is 1 mm at f/1.9, with a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1382 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.73853 | 0.12463 | 1.72 / 50.31 | element 1 |
| 2 | 2.26782 | 0.00103 | air |  |
| 3 | 0.31446 | 0.09801 | 1.6583 / 57.29 | element 2 |
| 4 | 0.62268 | 0.01642 | 1.65446 / 33.79 | element 3 |
| 5 | 0.23665 | 0.27818 | air |  |
| 6 | -0.31542 | 0.03665 | 1.69895 / 30.05 | element 4 |
| 7 | -5.25016 | 0.09698 | 1.691 / 54.8 | element 5 |
| 8 | -0.3915 | 0.00341 | air |  |
| 9 | 5.42416 | 0.05961 | 1.7495 / 35 | element 6 |
| 10 | -0.92029 | 0.63664 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.63664 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03029698-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.6583 here, 1.6228 there; index of
  surface 4: 1.65446 here, 1.64831 there.
