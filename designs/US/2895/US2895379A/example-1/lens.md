# Camera lens, 7 elements, 1 mm, f/2

- lens: US2895379A/example-1
- source: US2895379A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objectives". It has 7 elements with spherical surfaces only.
The focal length is 1 mm at f/2, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0267 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6462 | 0.0867 | 1.691 / 54.8 | element 1 |
| 2 | 2.7042 | 0.001 | air |  |
| 3 | 0.4829 | 0.151 | 1.691 / 54.8 | element 2 |
| 4 | -0.8083 | 0.1068 | 1.7 / 41.2 | element 3 |
| 5 | 0.2576 | 0.3124 | air |  |
| 6 | -0.2992 | 0.04 | 1.648 / 33.8 | element 4 |
| 7 | 0.7178 | 0.207 | 1.691 / 54.8 | element 5 |
| 8 | -0.5333 | 0.001 | air |  |
| 9 | -7.1736 | 0.09 | 1.651 / 58.6 | element 6 |
| 10 | -0.7853 | 0.069 | air |  |
| 11 | 0.996 | 0.093 | 1.651 / 58.6 | element 7 |
| 12 | -3.3146 | 0.424 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.424 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02895379-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.7 here, 1.7 there.
