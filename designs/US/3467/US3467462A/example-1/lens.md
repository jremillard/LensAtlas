# Camera lens, 5 elements, 100 mm, f/4

- lens: US3467462A/example-1
- source: US3467462A
- example: Example 1, page 5 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "LENS SYSTEM OF LOW CHROMATIC ABERRATION". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 1 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.9 | 5 | 1.5163 / 64 | element 1 |
| 2 | -796.43 | 3 | air |  |
| 3 | -117 | 1.5 | 1.7174 / 29.5 | element 2 |
| 4 | 86.77 | 0.2 | air |  |
| 5 | 26.6 | 4 | 1.5163 / 64 | element 3 |
| 6 | 46.32 | 20 | air |  |
| 7 | 52 | 4 | 1.6034 / 38 | element 4 |
| 8 | -751.74 | 11 | air |  |
| 9 | -18 | 1 | 1.5111 / 60.5 | element 5 |
| 10 | -58.21 | 40.16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 40.16 | mm | 0.161 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003467462_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 9 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- The table prints the radius of surface 9 as +18.00, claim 2 as -0.1800 F. Only the negative radius
  gives the printed focal length, so it is used.
