# Camera lens, 5 elements, 1 mm, f/2.1

- lens: US2720139A/example-1
- source: US2720139A
- example: Example 1, page 5 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four-membered photographic objective". It has 5 elements with
spherical surfaces only. The focal length is 1 mm at f/2.1, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.1142 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.56869 | 0.09265 | 1.744 / 44.7 | element 1 |
| 2 | 1.14447 | 0.03706 | air |  |
| 3 | 0.31689 | 0.11313 | 1.691 / 54.8 | element 2 |
| 4 | 0.84262 | 0.00488 | air |  |
| 5 | 0.99131 | 0.03413 | 1.7 / 30.3 | element 3 |
| 6 | 0.20529 | 0.22431 | air |  |
| 7 | -0.22608 | 0.02926 | 1.728 / 28.3 | element 4 |
| 8 | -0.31689 | 0.00146 | air |  |
| 9 | -5.91865 | 0.07558 | 1.691 / 54.8 | element 5 |
| 10 | -0.35226 | 0.6281 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02720139-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 5: 1.7 here, 1.7 there.
