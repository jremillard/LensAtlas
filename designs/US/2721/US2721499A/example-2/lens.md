# Wide-angle lens, 8 elements, 100 mm, f/4.5

- lens: US2721499A/example-2
- source: US2721499A
- example: Example 2, page 3 of the PDF
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens from the patent "Five component wide-angle objective". It has 8 elements with
spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 1.305 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.14 | 3.7 | 1.5038 / 66.7 | element 1 |
| 2 | 52.63 | 13.2 | air |  |
| 3 | 110.25 | 3.7 | 1.48697 / 70.3 | element 2 |
| 4 | 50.72 | 35 | air |  |
| 5 | 56.24 | 29.3 | 1.7205 / 50.3 | element 3 |
| 6 | 25.37 | 13.3 | 1.60739 / 59.5 | element 4 |
| 7 | -194.92 | 4.7 | air |  |
| 8 | -252.7 | 2.8 | 1.56993 / 57.5 | element 5 |
| 9 | 30.59 | 23.7 | 1.625 / 53.3 | element 6 |
| 10 | -25.51 | 18.2 | 1.71966 / 29.3 | element 7 |
| 11 | -57.38 | 39 | air |  |
| 12 | -40.15 | 9.8 | 1.642 / 58.1 | element 8 |
| 13 | -102.64 | 49.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US002721499_Example02_Tale01.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
