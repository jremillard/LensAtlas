# Camera lens, 9 elements, 1 mm, f/1.8

- lens: US3045547A/example-1
- source: US3045547A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High-speed photographic or cinematographic objective with wide image
angle". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/1.8, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.34 | 0.258 | 1.744 / 44.9 | element 1 |
| 2 | 1.927 | 1.098 | 1.5145 / 54.6 | element 2 |
| 3 | -3.304 | 0.037 | air |  |
| 4 | 5.97 | 0.489 | 1.74 / 28.2 | element 3 |
| 5 | -4.617 | 0.208 | 1.5111 / 60.5 | element 4 |
| 6 | 0.92 | 3.213 | air |  |
| 7 | 100.5 | 0.146 | 1.6727 / 32.2 | element 5 |
| 8 | 3.388 | 0.553 | 1.5687 / 63.1 | element 6 |
| 9 | -2.411 | 0.005 | air | stop |
| 10 | 4.044 | 0.393 | 1.6779 / 55.5 | element 7 |
| 11 | -8.571 | 0.005 | air |  |
| 12 | 2.763 | 0.53 | 1.6031 / 60.7 | element 8 |
| 13 | -1.998 | 0.115 | 1.6989 / 30.1 | element 9 |
| 14 | 6.61 | 1.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.9 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03045547-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 7: 100.5 here, 100.004 there; radius of
  surface 9: -2.411 here, -2.39016 there.
