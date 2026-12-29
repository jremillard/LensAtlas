# Camera lens, 6 elements, 1 mm, f/2

- lens: US2627204A/example-2
- source: US2627204A
- example: Example 2, page 6 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four-component gauss-type photographic objective of high
lighttransmitting capacity". It has 6 elements with spherical surfaces only. The focal length is 1
mm at f/2, with a half field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.09393 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.63214 | 0.05996 | 1.62139 / 60.3 | element 1 |
| 2 | 1.76011 | 0.004 | air |  |
| 3 | 0.43828 | 0.06395 | 1.65953 / 57 | element 2 |
| 4 | 1.0868 | 0.07195 | air |  |
| 5 | 0.97029 | 0.04896 | 1.64691 / 33.9 | element 3 |
| 6 | 0.27096 | 0.18886 | air |  |
| 7 | -0.26444 | 0.02198 | 1.63652 / 35.5 | element 4 |
| 8 | 0.77003 | 0.09693 | 1.69347 / 53.5 | element 5 |
| 9 | -0.37233 | 0.003 | air |  |
| 10 | 3.76623 | 0.07794 | 1.72381 / 38 | element 6 |
| 11 | -0.79382 | 0.6972 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 0.6972 | mm | 0.006 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 6 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02627204-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 2: 0.004 here, 0.000399992 there.
