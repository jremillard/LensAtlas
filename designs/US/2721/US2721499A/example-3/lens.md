# Wide-angle lens, 8 elements, 100 mm, f/3.4

- lens: US2721499A/example-3
- source: US2721499A
- example: Example 3, page 3 of the PDF
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.4
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens from the patent "Five component wide-angle objective". It has 8 elements with
spherical surfaces only. The focal length is 100 mm at f/3.4, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 3.4 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.19 | 3.4 | 1.5038 / 66.7 | element 1 |
| 2 | 73.8 | 17.8 | air |  |
| 3 | 162.28 | 3.4 | 1.48697 / 70.3 | element 2 |
| 4 | 74.64 | 56.2 | air |  |
| 5 | 76.38 | 40.1 | 1.7205 / 50.3 | element 3 |
| 6 | 33.62 | 18.2 | 1.60739 / 51 | element 4 |
| 7 | -267.23 | 6.4 | air |  |
| 8 | -346.44 | 3.9 | 1.56993 / 57.5 | element 5 |
| 9 | 41.93 | 34.3 | 1.625 / 59 | element 6 |
| 10 | -31.48 | 19.6 | 1.71966 / 29.3 | element 7 |
| 11 | -76.36 | 69.6 | air |  |
| 12 | -55.28 | 12.5 | 1.642 / 58.1 | element 8 |
| 13 | -93.62 | 20.4925 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02721499-3.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 4: 74.64 here, 73.5395 there; index of
  surface 9: 1.625 here, 1.62299 there.
